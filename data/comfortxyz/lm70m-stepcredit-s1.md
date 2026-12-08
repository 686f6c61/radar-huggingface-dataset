# comfortxyz/lm70m-stepcredit-s1

## Resumen

`comfortxyz/lm70m-stepcredit-s1` es un modelo de lenguaje de 70 millones de parametros con la misma forma que Pythia-70M (6 capas, anchura 512, 8 cabezas de atencion), entrenado desde cero por el autor independiente comfortxyz sobre el dataset no sujeto a copyright The Pile. Se trata de la semilla 1 de un conjunto de tres ejecuciones de entrenamiento (semillas 0, 1 y 2) pensadas para estudiar la dinamica de entrenamiento. No es un modelo destinado a produccion, sino un artefacto de investigacion liberado para revision.

Su valor diferencial no esta en el modelo en si, sino en el paquete de trazabilidad que lo acompana: instantaneas de todos los parametros en fp32 cada cierto numero de pasos, los identificadores de token de cada lote de entrenamiento, y un registro con el reparto exacto del cambio en la perdida de evaluacion entre ocho grupos de parametros (emb_in, capas L0-L5 y emb_out) mediante gradientes integrados. Ademas incluye, para cada ventana de 100 pasos, los valores de Shapley de un juego cooperativo de 8 jugadores sobre esa misma perdida.

Es relevante ahora porque ofrece un banco de pruebas reproducible para atribucion de credito por paso en el entrenamiento de modelos de lenguaje, un problema abierto en interpretabilidad y en el diseno de recetas de entrenamiento. Su licencia Apache 2.0 y el volumen de artefactos (12,1 GB) lo hacen directamente utilizable en laboratorios que investiguen atribucion, pero no como modelo de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-NeoX (forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas) |
| Parametros totales | 70 millones (aproximado, segun la forma de Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) para instantaneas y estado final |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX en su configuracion pequena, replicando la forma de Pythia-70M: 6 capas transformer, dimension de modelo 512 y 8 cabezas de atencion. Se entrena desde cero durante 30.000 pasos sobre The Pile (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia. La configuracion de entrenamiento es: lotes de 128 secuencias de 512 tokens, optimizador AdamW con betas (0,9, 0,95), weight decay 0,01, recorte de gradiente 1,0, tasa de aprendizaje maxima 1e-3 con 300 pasos de calentamiento y decaimiento coseno hasta el 10 %, en precision mixta fp16. La semilla controla la inicializacion y el orden de los datos.

La innovacion tecnica no esta en la arquitectura sino en el registro: para cada paso se calcula el cambio real en la perdida de evaluacion y su descomposicion exacta entre ocho grupos de parametros mediante gradientes integrados a lo largo del paso (integracion de Simpson adaptativa, con el error residual y el numero de subintervalos registrados). Adicionalmente, para cada ventana de 100 pasos se resuelve de forma exacta un juego cooperativo de 8 jugadores sobre la perdida de evaluacion, publicando los valores de Shapley y los valores de cada jugador individual y de cada par. El conjunto incluye instantaneas de todos los parametros en fp32 cada 10 pasos hasta 1.000, cada 50 hasta 5.000 y cada 100 despues, ademas del estado final con el estado de AdamW y el escalador de perdida en el paso 30.000.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 70M parametros y por los 512 tokens de contexto.
- Modelado de lenguaje de siguiente token; no se documentan capacidades de razonamiento, codigo o matematicas mas alla de lo esperable en esta escala.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento sobre The Pile sugiere predominio del ingles.
- Capacidad especial: trazabilidad completa de la dinamica de entrenamiento (instantaneas de parametros, tokens por lote, atribucion por paso y valores de Shapley por ventana).
- Reproducibilidad del flujo de datos: `logs/docs.csv`, `logs/settings.json` y `logs/order_check.txt` permiten reconstruir el orden de los documentos y verificar la perdida registrada.

## Casos de uso

- Investigacion en atribucion de credito: usar `logs/lca.csv` y `logs/split_100.csv` para validar metodos de atribucion (gradientes integrados, Shapley) contra valores exactos calculados sobre la perdida de evaluacion real.
- Estudio de dinamica de entrenamiento: comparar las tres semillas (0, 1, 2) para analizar la varianza en la trayectoria de la perdida y en el reparto de credito entre grupos de parametros.
- Analisis de la influencia de los datos: cruzar `tokens/tokens_AAAAAA_BBBBBB.npy` con `logs/docs.csv` para estudiar que documentos contribuyen al cambio de perdida en cada paso.
- Reproduccion de experimentos: cargar `final_state.pt` con `torch.load(path, map_location="cpu")` para reanudar o auditar el entrenamiento con el estado de AdamW y el escalador de perdida.
- Docencia y formacion: utilizar las instantaneas intermedias en fp32 para ilustrar la evolucion de los pesos capa a capa en un transformer pequeno.
- Desarrollo de metodos de interpretabilidad: emplear el modelo como banco de pruebas controlado de 70M parametros donde el coste computacional permite ejecutar barridos completos de atribucion.
- Verificacion de pipelines de datos: usar `logs/order_check.txt` y `logs/settings.json` para validar la reconstruccion del flujo de entrenamiento en infraestructuras propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de 70M parametros en fp32 ocupa aproximadamente 280 MB; en fp16, unos 140 MB. Las instantaneas y el estado final en fp32 suman el grueso del repositorio de 12,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para inferencia (RTX 3060, RTX 4090); para el analisis de atribucion y el calculo de Shapley conviene una GPU con al menos 16 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas.
- Opciones de despliegue: los pesos estan en formato `.pt` de PyTorch, por lo que la carga se realiza con `torch.load`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la conversion a safetensors o GGUF requeriria trabajo adicional por parte del usuario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comfortxyz/lm70m-stepcredit-s1 | 70M | 512 | Dinamica de entrenamiento y atribucion por paso | Apache 2.0 | Hugging Face |
| Pythia-70M | 70M | 2048 | Suite de modelos para interpretabilidad con checkpoints intermedios | Apache 2.0 | Hugging Face |
| GPT-Neo-125M | 125M | 2048 | Modelo base de referencia de EleutherAI | MIT | Hugging Face |

La comparacion con Pythia-70M es la mas directa por compartir forma y tokenizador; la diferencia clave es que Pythia publica checkpoints periodicos pero no la atribucion exacta por paso ni los tokens de cada lote. GPT-Neo-125M es una alternativa de escala similar sin el aparato de trazabilidad.

## Limitaciones y advertencias

- Modelo de investigacion liberado "para revision": el autor indica que el datasheet y el codigo de carga llegaran mas adelante, por lo que la API de uso no esta estabilizada.
- No es adecuado para produccion: 70M parametros y 512 tokens de contexto limitan severamente la calidad y el alcance de la generacion.
- Riesgo alto de alucinacion y de contenido incorrecto, inherente a un modelo de esta escala entrenado solo 30.000 pasos.
- Sesgos conocidos: no documentados, pero The Pile contiene sesgos de genero, raza y religion que el modelo reproducira.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento sobre The Pile implica un sesgo fuerte hacia el ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta pensado para ello y el autor no ofrece garantias.
- El repositorio de 12,1 GB incluye instantaneas y estados intermedios; conviene descargar solo los artefactos necesarios.
- Los pesos estan en `.pt` en fp32, lo que exige `torch.load` y no es directamente compatible con runners de inferencia habituales.
- Las etiquetas think no aparecen en la model card; no se documenta ningun modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s1
- Dataset The Pile (revision citada): https://huggingface.co/datasets/EleutherAI/pile
- Pythia (referencia de arquitectura y tokenizador): https://huggingface.co/EleutherAI/pythia-70m
- GPT-NeoX (arquitectura): https://github.com/EleutherAI/gpt-neox
