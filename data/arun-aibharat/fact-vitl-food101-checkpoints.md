# arun-AiBharat/FAct-vitL-food101-checkpoints

## Resumen

FAct-vitL-food101-checkpoints es una coleccion de 12 checkpoints de PyTorch publicados por el usuario arun-AiBharat en Hugging Face, resultantes de un estudio de entrenamiento desde cero de un Vision Transformer grande (ViT-L, 86,6 M de parametros) sobre el dataset Food-101 a resolucion 224 px. El objetivo del estudio es comparar una activacion de Fourier globalmente compartida (FAct, con K=2) frente a una activacion fija estandar.

El repositorio no contiene un modelo listo para produccion, sino los pesos intermedios y finales de las distintas ramas experimentales (activacion FAct o estandar, aumento de datos estandar o agresivo, y varias semillas), lo que lo convierte en material de investigacion para reproducir o analizar el efecto de la activacion FAct en tareas de clasificacion de imagenes.

Por su naturaleza, es relevante para investigadores interesados en funciones de activacion alternativas en arquitecturas ViT y en la reproducibilidad de experimentos de vision por computador. No esta ajustado para uso downstream y el autor lo publica explicitamente como copia de seguridad de la ejecucion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer grande (ViT-L) |
| Parametros totales | 86,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), 12 checkpoints de 1,13 GiB cada uno; tamano total del repo 14,6 GB |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer de escala grande (ViT-L) con 86,6 M de parametros, entrenado desde cero sobre Food-101 con imagenes de 224 px. El estudio compara dos variantes de la funcion de activacion: una activacion de Fourier globalmente compartida denominada FAct con K=2, y una activacion fija estandar. Ademas, se cruzan dos regimenes de aumento de datos (estandar y agresivo, etiquetado como heavyaug) y varias semillas (por defecto y semilla 1 en las ramas heavyaug).

Para cada combinacion de brazo experimental se conservan dos checkpoints: el de mejor validacion (best) y el de la ultima epoca (final). Los nombres de fichero siguen el patron `cv_food101_224_<arm>_fromscratch_vitL[_heavyaug]_{best,final}.pt`. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens o imagenes vistas, la composicion exacta del dataset, el optimizador, la tasa de aprendizaje ni si se aplico algun tipo de ajuste posterior.

## Capacidades

- Clasificacion de imagenes de comida en las 101 categorias de Food-101.
- Extraccion de caracteristicas visuales mediante el backbone ViT-L entrenado desde cero.
- Evaluacion comparativa de funciones de activacion (FAct K=2 frente a activacion fija) en condiciones controladas.
- Analisis de robustez frente a distintos regimenes de aumento de datos (estandar y agresivo).
- Reproducibilidad experimental gracias a la conservacion de checkpoints best y final por brazo y semilla.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Investigacion sobre funciones de activacion en ViT: cargar los checkpoints FAct y estandar y comparar curvas de validacion para evaluar el impacto de la activacion de Fourier globalmente compartida en la convergencia y la precision.
- Reproduccion de experimentos: utilizar los pesos best y final de cada brazo para replicar los resultados del estudio o auditar la variabilidad entre semillas.
- Estudio de aumento de datos: comparar las ramas con aumento estandar y heavyaug para medir el efecto de la agresividad del data augmentation en un ViT-L entrenado desde cero.
- Linea base para fine-tuning en clasificacion de alimentos: emplear el checkpoint standard como punto de partida para tareas relacionadas con reconocimiento de platos o ingredientes, sabiendo que no esta ajustado para downstream.
- Analisis de representaciones: extraer embeddings del backbone ViT-L para estudiar la geometria del espacio de caracteristicas bajo distintas activaciones.
- Docencia y formacion: usar el conjunto de checkpoints como ejemplo practico de diseno experimental con multiples brazos, semillas y criterios de seleccion (best frente a final).
- Auditoria de robustez: evaluar como cambia el rendimiento entre el checkpoint de mejor validacion y el de ultima epoca para detectar sobreajuste o inestabilidad en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa 1,13 GiB en punto flotante; en FP32 el modelo de 86,6 M de parametros ocupa aproximadamente 0,35 GB de pesos, y el resto del fichero corresponde a estado del optimizador u otros tensores del entrenamiento. Para inferencia en FP32 se puede estimar un consumo de VRAM de entre 1 y 2 GB incluyendo activaciones a 224 px.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; para reentrenamiento o fine-tuning se recomiendan GPUs de gama alta (A100, H100, RTX 4090) por el coste de entrenar un ViT-L desde cero.
- Cabe en GPU de consumo: si, en GPUs como RTX 3060, RTX 4060, RTX 4070 o superiores para inferencia; para entrenamiento completo desde cero se requiere una GPU de mayor capacidad o tecnicas de acumulacion de gradientes y precision mixta.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`), exportacion a TorchScript o ONNX para inferencia optimizada; no se proporcionan pesos en GGUF ni integracion con vLLM, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAct-vitL-food101-checkpoints | 86,6 M | imagen 224 px | Clasificacion Food-101 | Apache 2.0 | Hugging Face (repo de checkpoints) |
| ViT-L/16 (Google, ImageNet-21k) | ~304 M | imagen 224 px | Clasificacion general de imagenes | Apache 2.0 (segun variante) | Hugging Face / timm |
| ViT-B/16 (Google) | ~86 M | imagen 224 px | Clasificacion general de imagenes | Apache 2.0 (segun variante) | Hugging Face / timm |
| DeiT-Base | ~86 M | imagen 224 px | Clasificacion de imagenes | Apache 2.0 | Hugging Face / timm |

Nota: la comparativa se basa en arquitecturas ViT de tamano similar o en el mismo rango de parametros; no se dispone de resultados de benchmarks del modelo FAct para comparar numericamente con estas alternativas.

## Limitaciones y advertencias

- El autor indica explicitamente que son checkpoints de investigacion publicados como copia de seguridad del entrenamiento y que no estan ajustados para uso downstream.
- No se han publicado metricas de rendimiento (precision, top-1, top-5) en la informacion disponible, por lo que no se puede evaluar su calidad frente a alternativas.
- Entrenado exclusivamente sobre Food-101; su generalizacion a otras tareas de vision no esta garantizada.
- Cada checkpoint pesa 1,13 GiB e incluye probablemente estado del optimizador, lo que incrementa el tamano del repositorio (14,6 GB) y complica su despliegue directo.
- No dispone de capacidades linguisticas, de generacion de texto ni de tool calling; no es adecuado para tareas de NLP.
- La licencia Apache 2.0 permite uso comercial, pero al no estar ajustado para produccion se recomienda validar su rendimiento antes de cualquier uso real.
- Riesgo de sesgo en las clases de Food-101 y en la distribucion de imagenes del dataset original, no documentado en la informacion disponible.
- No se especifican detalles de cuantizacion ni formatos optimizados para inferencia en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arun-AiBharat/FAct-vitL-food101-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
