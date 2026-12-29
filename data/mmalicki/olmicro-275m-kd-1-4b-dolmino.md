# mmalicki/olmicro-275m-kd-1.4b-dolmino

## Resumen

OlMicro 275M KD 1.4B Dolmino es un checkpoint experimental de destilacion de conocimiento (knowledge distillation) publicado por el usuario mmalicki en Hugging Face. Se trata de un ajuste continuado a partir del checkpoint final de la etapa 1 del modelo base allenai/olmicro-275m-base (275,5 millones de parametros de pesos completos), que aprende de la distribucion completa de siguiente token de un profesor congelado de la familia Olmicro de 1.4B, situado al final de la etapa 2.

El modelo utiliza datos del mix allenai/dolma3_dolmino_mix-100B-1025 y se enmarca en la linea experimental olmicro (tags safetensors, knowledge-distillation, custom_code). Su relevancia ahora es limitada: es un artefacto de investigacion con 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026, pensado para estudiar si la destilacion de la distribucion completa del profesor sobre documentos empaquetados mejora un estudiante de 275M frente a inicializaciones previas.

El estado del entrenamiento es un checkpoint intermedio: 1.310.720 tokens de entrenamiento frente a un objetivo de 1.000.000.000 de tokens de prediccion, por lo que no debe considerarse un modelo finalizado ni listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmicro (implementacion propia con custom_code; detalles internos no disponibles) |
| Parametros totales | 275.493.760 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (empleada en validacion; no se declara maxima oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,3 GB; requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

No se dispone de la descripcion interna de la arquitectura Olmicro en la informacion proporcionada; el modelo se distribuye con codigo propio del Hub (custom_code), por lo que su carga requiere trust_remote_code=True tras inspeccionar la implementacion incluida. Partiendo del checkpoint final de la etapa 1 de allenai/olmicro-275m-base, se aplica un ajuste continuado de destilacion con un profesor congelado de 1.4B de la misma familia al final de la etapa 2.

La funcion de perdida combina un 70 % de KL hacia adelante escalada por la temperatura al cuadrado (T=2) sobre la distribucion completa de siguiente token del profesor, y un 30 % de entropia cruzada dura de siguiente token. Los documentos se empaquetan y la validacion usa archivos separados del mismo mix (allenai/dolma3_dolmino_mix-100B-1025), aunque el autor admite que el profesor pudo haber visto esos archivos, lo que introduce una posible fuga en la evaluacion. Los cambios respecto a la inicializacion incluyen el efecto del entrenamiento adicional y no existe un control emparejado solo con entropia cruzada. El objetivo es de 1.000.000.000 tokens de prediccion, y el checkpoint publicado corresponde a 1.310.720 tokens.

## Capacidades

- Generacion de texto autoregresiva de siguiente token, en el marco experimental del proyecto olmicro.
- Aprendizaje por destilacion de la distribucion completa del profesor (KL al 70 % con T=2) mas 30 % de CE dura.
- Entrenamiento y validacion sobre documentos empaquetados del mix Dolmino (dolma3_dolmino_mix-100B-1025).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, multilingue, vision, audio o thinking mode: no disponibles en la informacion proporcionada.
- Modo de ejecucion: requiere cargar el codigo personalizado del repositorio (trust_remote_code=True) e inspeccionarlo previamente.

## Casos de uso

- Estudio de destilacion en tamano pequeno: servir como estudiante de 275M que aprende la distribucion completa de un profesor de 1.4B, para analizar el efecto de la KL sobre la perdida de entropia cruzada.
- Investigacion de mezclas de datos: evaluar el mix allenai/dolma3_dolmino_mix-100B-1025 con archivos de validacion separados del mismo conjunto, replicando la perplejidad de validacion sobre 192.512 tokens con contexto de 2048.
- Reproduccion experimental: el autor incluye archivos run.json e instructions.md para replicar las revisiones exactas y el pipeline de entrenamiento; util para laboratorios que validan resultados de destilacion.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede reutilizarse como inicializacion para continuar el entrenamiento hasta el objetivo de 1.000 millones de tokens.
- Analisis de fugas de evaluacion: el propio diseno advierte que el profesor pudo ver los archivos de validacion, lo que lo convierte en un caso util para estudiar sesgos de medicion en destilacion.
- Pruebas de integracion de codigo personalizado: su uso con trust_remote_code permite validar pipelines que cargan implementaciones Olmicro no estandar en entornos de investigacion.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad de validacion sobre 192.512 tokens con contexto de 2048 tokens.

| Modelo | PPL |
|---|---:|
| Profesor (OlMicro 1.4B, final de etapa 2) | 8,1603 |
| Inicializacion (checkpoint 0) | 13,6463 |
| Checkpoint 1.310.720 tokens | 13,6224 |

La mejora frente a la inicializacion es de 0,0239 puntos de perplejidad tras 1.310.720 tokens. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits: aproximadamente 0,55 GB solo para pesos (275.493.760 parametros), mas overhead de activaciones y contexto; en 8 bits, unos 0,28 GB; en 4 bits, unos 0,14 GB. No se han publicado mediciones reales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090) incluso en fp16.
- Cabe en consumer GPU: si, dado el tamano de 275M; no hay datos concretos de latencia ni throughput.
- Opciones de despliegue: no se ofrece formato GGUF en el repo, por lo que llama.cpp u Ollama requeririan conversion previa; vLLM o TGI no estan verificados con el codigo personalizado Olmicro. La via documentada es cargar con transformers usando trust_remote_code=True y el codigo incluido.
- Latencia y throughput estimados: no disponibles; el tamaño del repo (3,3 GB) sugiere pesos en mayor precision que fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmalicki/olmicro-275m-kd-1.4b-dolmino | 275,5 M | 2048 (validacion) | PPL val. 13,6224 | Apache 2.0 | Hub, 0 descargas, checkpoint intermedio |
| allenai/olmicro-275m-base | 275 M (aprox.) | no disponible | PPL val. 13,6463 (como inicializacion) | no disponible en la informacion | Hub (modelo base) |
| Profesor OlMicro 1.4B (final de etapa 2) | 1.400 M (aprox.) | no disponible | PPL val. 8,1603 | no disponible en la informacion | Referenciado en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 1.310.720 de los 1.000.000.000 de tokens objetivo; la mejora en perplejidad es minima (13,6463 a 13,6224).
- El profesor pudo haber visto los archivos de validacion, por lo que la perplejidad del profesor (8,1603) no es una referencia limpia.
- No existe control emparejado solo con entropia cruzada, de modo que el efecto aislado de la KL no puede atribuirse con rigor.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Idiomas soportados y limitaciones linguisticas: no disponibles.
- La carga exige trust_remote_code=True con codigo personalizado; solo debe usarse tras auditar la implementacion incluida.
- Licencia Apache 2.0: permite uso comercial segun sus terminos, pero el autor la declara experimental y sin garantias de calidad.
- No hay formato GGUF ni cuantizaciones publicadas, lo que limita el despliegue con herramientas como llama.cpp u Ollama sin conversion propia.
- Sin descargas ni likes registrados: no hay evidencia comunitaria de estabilidad o resultados reproducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-kd-1.4b-dolmino
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Dataset: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-100B-1025
- Archivos de reproduccion citados en la model card: run.json e instructions.md (dentro del repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
