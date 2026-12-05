# Duckets/Arete-27B-Uncensored-Splash

## Resumen

Arete-27B-Uncensored-Splash es una conversión a formato MLX 4-bit del modelo Arete-27B-Uncensored de SargeDev, que a su vez es una edición "abliterated" (sin rechazos aprendidos) del Arete-27B de Nous Research. El modelo original pertenece a la familia Qwen3.5-27B y esta empaquetado especificamente para el runtime Splash de Inco AI y para LM Studio. Lo mantiene el usuario Duckets y se distribuye con licencia Apache-2.0.

La relevancia de esta ficha radica en que el repositorio cambio de formato: la version anterior contenia un paquete Splash heredado que ya no es compatible con LM Studio ni con las versiones actuales de Splash. La version actual es un checkpoint MLX 4-bit (cuantizacion afín, grupo de 64) convertido con mlx_vlm desde el release BF16 de SargeDev, y que Splash 1.3.1 o superior y el runtime Splash de LM Studio sirven de forma directa.

El modelo es exclusivamente de texto: la edicion de SargeDev elimina la torre de vision, por lo que esta conversion tampoco procesa imagenes. Con 26.895.998.464 parametros (unos 26,9 mil millones) y un contexto declarado de 256K tokens, esta pensado para inferencia local en hardware Apple Silicon de gama alta, no para despliegues en GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5-27B, segun la model card) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | 4-bit MLX (afín, group size 64); existe build GGUF en el repo de SargeDev |
| Idiomas soportados | Ingles (etiqueta `language: en`); no disponible informacion adicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); GGUF disponible por separado |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso de la familia Qwen3.5-27B, en la linea que el autor denomina familia Splash Qwen3.8-27B. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se explicita es el proceso de "abliteracion": la edicion de SargeDev elimina los comportamientos de rechazo del modelo base Arete-27B de Nous Research, y esa edicion se convierte aqui a MLX 4-bit con mlx_vlm partiendo del release BF16.

La innovacion tecnica relevante no esta en el entrenamiento sino en el empaquetado para inferencia. Splash empareja automaticamente el draft DFlash2 de la familia (`incoai/Qwen3.8-27B-DFlash2`) al cargar el modelo, lo que habilita decodificacion especulativa; ese emparejamiento queda registrado en el fichero `splash-prep.json`. La conversion MLX usa cuantizacion afín de 4 bits con grupo de 64, un esquema habitual en mlx para preservar calidad a bajo ancho de bit.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico basico: la model card verifica 17 x 23 = 391 y raiz de 169 = 13 en M5 Max.
- Modo de razonamiento (etiquetas think) heredado de la familia Qwen3.5, aunque la model card no lo detalla explicitamente.
- Sin capacidades de vision: la torre visual fue eliminada en la edicion de SargeDev.
- Sin rechazos aprendidos (uncensored), lo que amplia el rango de respuestas pero elimina las salvaguardas del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del modo think.
- Capacidades multilingues: solo se declara ingles; no hay informacion sobre otros idiomas.

## Casos de uso

- Inferencia local en Apple Silicon: cargar el checkpoint MLX 4-bit en LM Studio con el runtime Splash o el motor MLX permite ejecutar un modelo de 27B en un Mac de gama alta sin GPU dedicada, aprovechando la cuantizacion de 4 bits para reducir el peso en memoria.
- Procesamiento de documentos largos: con 256K tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada, util para resumen y extraccion de entidades en local.
- Generacion creativa sin filtros: la edicion abliterated resulta adecuada para escritura de ficcion, guiones o roleplay donde los rechazos del modelo base interrumpirian el flujo; debe usarse con supervision humana por la ausencia de salvaguardas.
- Prototipado de asistentes conversacionales en ingles: sirve como backend local para pruebas de UX conversacional antes de pasar a un modelo alojado, con la ventaja de no enviar datos a terceros.
- Investigacion sobre alineacion y abliteracion: comparar las respuestas de esta edicion con las del Arete-27B original de Nous Research permite estudiar el efecto de eliminar los rechazos en el comportamiento del modelo.
- Analisis de texto sensible en local: al ejecutarse en el propio equipo, permite procesar material confidencial (legal, medico, periodistico) sin salir del dispositivo, algo critico cuando el contenido no puede enviarse a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es de velocidad: aproximadamente 74 tokens por segundo en decodificacion con Splash 1.7.3 (modo solo texto, `--language-only`) a contexto completo de 256K, medida en un Mac con chip M5 Max y 128 GB de memoria unificada.

## Requisitos de hardware

- Memoria: el repo ocupa 32,5 GB; el checkpoint MLX 4-bit necesita del orden de 16-18 GB de memoria unificada para los pesos, mas la cache KV, que crece con el contexto y puede ser muy exigente a 256K tokens.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada (unica configuracion citada por el autor).
- GPU CUDA: no soportadas por este repo; para NVIDIA habria que usar el build GGUF de SargeDev o convertir el BF16.
- GPU de consumo: no aplica a esta conversion MLX; en el ecosistema GGUF, un modelo de 27B en 4 bits ronda los 16 GB y encaja en GPUs con 24 GB de VRAM o mas, aunque no hay datos oficiales para esta edicion.
- Despliegue: Splash CLI (`splash serve --model Duckets/Arete-27B-Uncensored-Splash --language-only`), LM Studio con runtime Splash o motor MLX, y llama.cpp/Ollama mediante el GGUF de SargeDev.
- Throughput: ~74 tok/s en decodificacion con decodificacion especulativa DFlash2 en M5 Max, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Arete-27B-Uncensored-Splash (este) | ~26,9B | 256K | MLX 4-bit | Apache-2.0 | Solo texto, abliterated, orientado a Apple Silicon |
| NousResearch/Arete-27B | ~27B | No disponible | safetensors BF16 | No disponible | Modelo base original, con salvaguardas |
| SargeDev/Arete-27B-Uncensored | ~27B | No disponible | BF16 y GGUF | Apache-2.0 | Edicion abliterated de origen, con torre de vision eliminada |
| incoai/Qwen3.8-27B-DFlash2 | No disponible | No disponible | Draft para Splash | No disponible | Borrador de decodificacion especulativa, no un modelo autonomo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los rechazos aprendidos implica que puede generar contenido danino, ofensivo o ilegal sin filtro; requiere supervision humana y politicas de uso estrictas en cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos de 27B, agravado por la ausencia de salvaguardas y por la falta de datos de evaluacion publicados.
- Solo texto: no procesa imagenes pese a que la familia Qwen3.5 original pudiera tener capacidades multimodales.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto: los 256K tokens declarados exigen una cache KV muy grande; en equipos con menos de 64 GB de memoria unificada habra que reducir el contexto.
- Compatibilidad: los paquetes Splash heredados ya no funcionan con LM Studio ni con Splash actual; hay que usar Splash 1.3.1 o superior.
- Ecosistema: la conversion MLX solo sirve en Apple Silicon; para otras plataformas hay que acudir al GGUF de SargeDev o al BF16 original.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Arete-27B-Uncensored-Splash
- Modelo base abliterated: https://huggingface.co/SargeDev/Arete-27B-Uncensored
- Build GGUF del modelo base: https://huggingface.co/SargeDev/Arete-27B-Uncensored-GGUF
- Modelo original de Nous Research: https://huggingface.co/NousResearch/Arete-27B
- Draft DFlash2 para Splash: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
