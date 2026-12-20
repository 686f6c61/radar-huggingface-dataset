# krasaee/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse Glimmer 1.5 30B MLX 8-bit es una conversión no oficial del modelo meta-models/Muse-Glimmer-1.5-30B de Meta a formato MLX cuantizado en 8 bits, publicada por el usuario krasaee. El objetivo es ejecutar el modelo en Apple Silicon (Mac con chip M) mediante la librería mlx-lm, reduciendo el peso de 57 GB en BF16 a unos 28-29,6 GB en 8 bits con una pérdida mínima de calidad: la perplejidad pasa de 2,818 a 2,820 y el 98,6 % de los tokens predichos coinciden con el modelo original en una prueba de 24 fragmentos de 1.024 tokens.

La conversión es solo de texto: los pesos de visión se han eliminado, por lo que el modelo no acepta imágenes ni vídeo. La cuantización se realizó con mlx-lm 0.32.2 en modo affine con tamaño de grupo 64, directamente desde los pesos BF16 originales. Se distribuye bajo licencia Apache 2.0, la misma del modelo base, e incluye los ficheros LICENSE y USAGE_POLICY.md de Meta.

Es relevante porque permite ejecutar localmente un modelo de 30.000 millones de parámetros en hardware Apple Silicon con memoria unificada, algo que en BF16 requeriría unos 57 GB y que en 8 bits cabe en equipos con 30 GB o más de memoria unificada, manteniendo prácticamente la misma calidad que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles exactos no disponibles) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el autor indica que ~30 GB de memoria unificada cubren 8k de contexto y más para contextos mayores) |
| Tipos de cuantizacion | 8-bit affine, group size 64 (existe versión 4-bit de mlx-community) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base meta-models/Muse-Glimmer-1.5-30B en la información proporcionada. El modelo es un transformer de 30.000 millones de parámetros orientado a generación de texto y conversación, con un modo de razonamiento cuyos tokens se emiten con etiquetas think.

La conversión a MLX 8-bit se realizó con mlx-lm 0.32.2 aplicando cuantización affine con tamaño de grupo 64 sobre los pesos BF16 originales. Según las mediciones del autor en 24 fragmentos de 1.024 tokens de código Python y documentación en inglés, la perplejidad del modelo cuantizado es 2,820 frente a 2,818 del BF16 original, y el 98,6 % de los tokens de mayor probabilidad coinciden. La versión 4-bit de mlx-community eleva la perplejidad a 3,147 y baja la coincidencia al 90,2 %. El autor advierte que esta prueba es pequeña y de un solo tipo de texto, no un benchmark de capacidad de programación.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Razonamiento con modo de pensamiento (emite etiquetas think en las respuestas).
- Soporte de tool calling / function calling: mlx_lm.server 0.32.2 devuelve correctamente las llamadas a herramientas.
- Uso como agente de terminal mediante el servidor local kas, con integración probada en opencode 1.19.6 (el agente ejecutó un test fallido, corrigió el bug y volvió a ejecutar el test).
- Compatibilidad con clientes de la Anthropic Messages API a través del servidor kas (no todos probados).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión: los pesos de imagen y vídeo se han eliminado en esta conversión.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede ejecutarse con mlx_lm.chat o con el servidor kas y un cliente como opencode, resolviendo tareas de edición de código y ejecución de tests sin enviar datos a la nube, gracias a su ventana de contexto de al menos 8k tokens.
- Agente de terminal autónomo: mediante `kas serve` y `kas`, el modelo actúa como agente local que ejecuta comandos, interpreta errores y aplica correcciones en un bucle de varios pasos.
- Servidor de inferencia compatible con la API de Anthropic: `kas serve` expone un endpoint que permite conectar clientes existentes de la Messages API y usar el modelo como backend de texto.
- Prototipado de tool calling en local: mlx_lm.server devuelve las llamadas a funciones correctamente, lo que permite integrar el modelo en flujos con herramientas externas durante el desarrollo en Apple Silicon.
- Generación de documentación y texto técnico: la prueba de perplejidad del autor sobre documentación en inglés sugiere buen rendimiento en texto técnico; el modelo puede usarse para redactar y resumir documentación en local.
- Evaluación y experimentación con cuantización en Apple Silicon: el modelo sirve como referencia para comparar 8-bit frente a 4-bit (perplejidad 2,820 frente a 3,147) en proyectos que necesitan decidir el equilibrio entre memoria y calidad.
- Chat conversacional privado en escritorio: con ~30 GB de memoria unificada y una velocidad de 7-8 tokens/s de escritura, es viable para asistencia conversacional local con contexto de 8k tokens donde la privacidad es prioritaria.

## Benchmarks y rendimiento

| Modelo | Tamano | Perplejidad | Coincidencia de token top-1 con el original |
|---|---|---|---|
| Meta BF16 (original) | 57 GB | 2,818 | 100 % |
| Este modelo, 8-bit | 28 GB | 2,820 | 98,6 % |
| MLX 4-bit (mlx-community) | 15 GB | 3,147 | 90,2 % |

Medición del autor sobre 24 fragmentos de 1.024 tokens de código Python y documentación en inglés; no es un benchmark de capacidad de programación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada: unos 30 GB libres para contexto de 8k tokens, y más para contextos mayores. El repositorio ocupa 29,6 GB.
- Hardware objetivo: Apple Silicon (MLX). El autor reporta pruebas en un M3 Max.
- Rendimiento medido en M3 Max: aproximadamente 7-8 tokens/s de escritura y 110-130 tokens/s de lectura.
- No cabe en GPU consumer NVIDIA con el formato MLX; para esas GPUs habría que usar el modelo base en otro formato.
- Alternativa ligera: la versión MLX 4-bit de mlx-community ocupa 15 GB, aproximadamente la mitad.
- Despliegue: mlx-lm (>=0.32.2) con `mlx_lm.chat` y `mlx_lm.server`; servidor local kas (`kas serve`) con agente de terminal; clientes compatibles con la Anthropic Messages API a través de kas.
- Caveat de servidor: mlx_lm.server 0.32.2 devuelve bien las tool calls, pero no separa el razonamiento del modelo: las respuestas contienen texto sin procesar del tipo `to=self<|message|>...`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B MLX 8-bit (este) | 30B | No disponible (>=8k en ~30 GB) | Perplejidad 2,820; 98,6 % coincidencia top-1 | Apache 2.0 | Hugging Face, formato MLX |
| Muse Glimmer 1.5 30B BF16 (original de Meta) | 30B | No disponible | Perplejidad 2,818; referencia | Apache 2.0 | Hugging Face, 57 GB |
| Muse Glimmer 1.5 30B MLX 4-bit (mlx-community) | 30B | No disponible | Perplejidad 3,147; 90,2 % coincidencia top-1 | Apache 2.0 | Hugging Face, 15 GB |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Meta; para producción conviene validar frente al modelo original.
- Solo texto: los pesos de visión se han eliminado, por lo que no procesa imágenes ni vídeo.
- La medición de calidad del autor es una prueba pequeña (24 fragmentos de un solo tipo de texto) y no un benchmark de capacidad de programación ni de razonamiento.
- El razonamiento no se separa en mlx_lm.server 0.32.2: las respuestas incluyen texto sin procesar con etiquetas think y marcadores internos, lo que complica el parseo en producción.
- Requiere ~30 GB de memoria unificada para 8k de contexto, lo que excluye equipos Apple Silicon de gama baja; la velocidad de generación (7-8 tokens/s en M3 Max) limita su uso interactivo intensivo.
- Sesgos conocidos: no disponibles en la información proporcionada; se remite a la model card del modelo original de Meta.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias generales del modelo base.
- Idiomas soportados: no disponibles; la única evaluación mencionada es en inglés.
- Licencia Apache 2.0 con los ficheros LICENSE y USAGE_POLICY.md de Meta incluidos; deben revisarse las políticas de uso del modelo base antes de un despliegue comercial.
- Compatibilidad de clientes: solo opencode 1.19.6 está probado con el servidor kas; otros clientes de la Anthropic Messages API no han sido verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krasaee/Muse-Glimmer-1.5-30B-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión MLX 4-bit: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit
- Servidor y agente kas: https://github.com/quantumwake/kas
- Configuración de opencode para kas: https://github.com/quantumwake/kas/blob/main/examples/opencode/opencode.json
