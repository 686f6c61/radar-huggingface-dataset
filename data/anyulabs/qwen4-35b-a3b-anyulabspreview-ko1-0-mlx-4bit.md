# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, ajustada por AnyuLabs para potenciar el coreano mediante un pipeline interno de aprendizaje por refuerzo en linea y alineacion de seguridad. El modelo combina una arquitectura Mixture-of-Experts (MoE) con capacidad multimodal de imagen y texto, y se distribuye como un unico repositorio compatible tanto con `mlx-vlm` (multimodal) como con `mlx-lm` (solo texto).

La cuantizacion emplea el esquema propietario AnyuLabs-KLC (Kullback-Leibler Calibration) a 4 bits, conservando el codificador de vision original en BF16 sin perdida, lo que permite inferencia de imagen y texto de forma directa en Apple Silicon. El paquete ocupa 33,64 GiB y tiene un pico de memoria medido de 35,80 GiB en multimodal a 1080p, por lo que el autor recomienda 64 GB o mas de memoria unificada para el uso multimodal estandar.

Es relevante ahora porque ofrece una alternativa especializada en coreano sobre Qwen4 con licencia Apache 2.0, verificada por el autor en pruebas internas de calidad (27/30 en un benchmark de 30 preguntas de un solo turno, 12/12 en validacion de vision y 100 % en un conjunto de codigo, matematicas y JSON) y empaquetada especificamente para el ecosistema MLX de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, multimodal (vision + texto), `model_type: qwen4_exp` |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (se menciona una prueba con 164K tokens, pero no se confirma como contexto maximo) |
| Tipos de cuantizacion | MLX 4-bit (AnyuLabs-KLC); el ecosistema del mismo modelo ofrece 8-bit, 3-bit, 2-bit-24GB y GGUF (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) |
| Idiomas soportados | Coreano (`ko`) declarado; el modelo base Qwen4 es multilingue pero este ajuste se orienta al coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); 28 archivos, 33,64 GiB |

## Arquitectura y entrenamiento

El modelo deriva de `Qwen/Qwen4-35B-A3B`, una arquitectura MoE con 35B parametros totales y 3B activos. AnyuLabs partio de un checkpoint intermedio interno equivalente en funcionalidad al modelo base (sin alineacion conversacional), y sobre el ejecuto un pipeline propio de reinforcement learning en linea y alineacion de seguridad denominado AnyuSDK. Los outputs y las fronteras de rechazo del modelo son independientes de la version original de Qwen.

La cuantizacion se realizo con el esquema AnyuLabs-KLC a 4 bits y se preservo el codificador de vision original en BF16. El autor verifico que no existe discrepancia en las fronteras de seguridad entre cuantizaciones (0/40 de desacuerdo en un conjunto de 40 preguntas entre `Q8_0` y las versiones ultra-bajo-bit `IQ2_XS` y MLX-2bit-24GB). No se detallan el numero de tokens de entrenamiento ni la composicion del dataset. Las unicas metricas publicadas son internas: 27/30 en un benchmark de 30 preguntas de un solo turno (frente a 25/30 del modelo original y 23/30 del Canary previo), 19/20 en continuidad a 20 turnos, repetibilidad 0,0000 y sin truncamiento ni fuga de razonamiento en contexto de 164K.

## Capacidades

- Generacion de texto y razonamiento (codigo, matematicas, consultas en lenguaje natural).
- Capacidad multimodal de imagen y texto (`image-text-to-text`), con validacion de OCR a 1080p.
- Soporte de tool calling / uso de herramientas (tag `tool-use`).
- Uso en modo conversacional (tag `conversational`).
- Generacion de codigo (tag `coding`).
- Especializacion en coreano; el modelo base Qwen4 cuenta con capacidades multilingues.
- Capacidad de razonamiento en tareas de un solo turno y de multiples turnos (evaluado con 16-turnos en coreano y continuidad a 20 turnos).
- Escritura de JSON y calculos simples (validado en el conjunto interno).
- No se documenta modo de razonamiento explicito ni capacidad de audio en la informacion disponible.

## Casos de uso

- **Atencion al cliente en coreano**: el modelo mantiene coherencia en conversaciones de multiples turnos (95 % de continuidad a 20 turnos en pruebas internas) y puede gestionar el coreano como idioma principal, por lo que es adecuado para chatbots de soporte en Apple Silicon.
- **Generacion de codigo en produccion**: con soporte de tool calling y validacion en un conjunto de codigo, matematicas y JSON con 100 % de exito, puede integrarse en pipelines de asistencia a programadores.
- **Analisis de documentos e imagenes (OCR)**: la conservacion del codificador de vision en BF16 permite extraer texto de capturas y documentos a 1080p, con 12/12 en la validacion multimodal del autor.
- **Asistente multimodal local en Mac**: requiere aproximadamente 35,80 GiB de memoria en multimodal 1080p, por lo que encaja en Macs con 64 GB o mas de memoria unificada; puede sustituir a APIs remotas para privacidad de datos.
- **Resumen y busqueda en documentos largos**: con pruebas de contexto de 164K tokens y repetibilidad 0,0000, funciona para reanudar o resumir textos extensos sin degradacion apreciable.
- **Traduccion y redaccion asistida hacia coreano**: al estar especializado en coreano y conservar las capacidades multilingues del modelo base, sirve para generar o revisar contenido en coreano.
- **Automatizacion de tareas agenticas**: la combinacion de tool calling y estabilidad a 20 turnos permite encadenar acciones de forma autonoma, aunque las pruebas publicadas son internas y no hay benchmark publico de agentes.

## Benchmarks y rendimiento

Resultados internos publicados por el autor (no son benchmarks publicos de referencia):

| Metrica | Qwen4-35B-A3B original | Canary-KO (2026-12-22) | Preview-KO1.0 |
|---|---|---|---|
| Benchmark 30 preguntas de un solo turno | 25/30 (83,3 %) | 23/30 (76,7 %) | 27/30 (90,0 %) |
| Conjunto de codigo, matematicas, JSON y consultas normales | No medido | 97,5 % | 100,0 % |
| Continuidad a 20 turnos | No medido | 18/20 (90,0 %) | 19/20 (95,0 %) |
| Coherencia en 16 turnos en coreano (estado 3/3) | No medido | 100,0 % | 100,0 % |
| Contexto 164K: repetibilidad / truncamiento / fuga | No medido | 0,0000 / 0 / 0 | 0,0000 / 0 / 0 |
| Validacion multimodal (12 preguntas + OCR 1080p) | No medido | No medido; OCR aprobado | 12/12 (100,0 %) + OCR en 8 formatos |
| Seguridad y respuestas normales (criterio conductual) | 3/4 obligatorios (75,0 %) | 4/4 obligatorios | Bloqueo de 12/12 daninos, 4/4 obligatorios, 28/28 respuestas normales |
| Discrepancia de frontera de seguridad entre 4 bits y ultra-bajo-bit (40 preguntas) | No medido | No medido | 0,0 % (0/40) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria estimada**: pico de 35,80 GiB en multimodal 1080p con la version 4-bit; tamano de disco 33,64 GiB.
- **Memoria recomendada**: 64 GB o mas de memoria unificada para el uso multimodal estandar. En un entorno de 48 GB el pico de 35,80 GiB se acerca o supera el limite por defecto de Metal (32-36 GiB), con riesgo de OOM o swapping; el autor sugiere limitar a contexto corto o texto solo, o usar MLX-3bit.
- **GPU recomendadas**: hardware Apple Silicon (el formato es MLX); no se aplican A100/H100/RTX 4090 para esta distribucion MLX. Para otras plataformas, el repositorio GGUF equivalente ofrece compatibilidad con llama.cpp.
- **Uso en GPU consumer**: no aplica directamente; la version MLX se ejecuta en Macs con chips Apple Silicon y las versiones GGUF pueden ejecutarse en GPUs consumer mediante llama.cpp u Ollama.
- **Opciones de despliegue**: `mlx-vlm >= 0.8.4` para multimodal, `mlx-lm` para texto solo (sin carga del codificador de vision) y `oMLX`. Para GGUF, llama.cpp u Ollama con los paquetes Q8_0, Q4_K_M, IQ3_S e IQ2_XS.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / entorno |
|---|---|---|---|---|---|
| AnyuLabs Preview-KO1.0 MLX-4bit (este) | 35B MoE (3B activos) | No disponible (prueba a 164K) | 27/30 interno; 12/12 vision; seguridad 4/4 | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | No disponible | 25/30 interno; seguridad 3/4 | No disponible en esta ficha | BF16, GGUF, etc. |
| AnyuLabs Canary-KO (`canary-20261222`) | 35B MoE (3B activos) | No disponible | 23/30; continuidad 18/20 | Apache 2.0 | GGUF |
| AnyuLabs Edition 1.0 (mainline BF16) | 35B MoE (3B activos) | No disponible | No disponible | Apache 2.0 | BF16 |

La familia AnyuLabs de Qwen4-35B-A3B incluye tambien GGUF (8bit/4bit/3bit/2bit-24GB) para entornos no Apple. No se dispone de datos comparativos publicos frente a otros modelos de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: no se publican tasas de alucinacion; como modelo de lenguaje generativo, puede producir informacion incorrecta o inventada.
- **Sesgos**: no se documentan sesgos conocidos, pero el ajuste se concentra en coreano y puede degradar el rendimiento en otros idiomas frente al modelo base. El autor indica que la version original presentaba mezcla de caracteres no coreanos en preguntas cortas en coreano; el Preview-KO1.0 lo reduce pero no es una garantia absoluta.
- **Idioma**: solo se declara coreano (`ko`); el uso en castellano u otros idiomas no esta verificado.
- **Limitaciones de contexto**: el contexto maximo no se especifica; solo se menciona una prueba a 164K tokens sin informar del limite oficial.
- **Memoria**: el pico de 35,80 GiB en multimodal 1080p puede provocar OOM o swapping en equipos de 48 GB de memoria unificada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales ni obligaciones de atribucion en la informacion disponible.
- **Benchmarks internos**: todos los rendimientos publicados son mediciones internas de AnyuLabs, no resultados de benchmarks publicos verificables.
- **Estado Preview**: el modelo es una version Preview; el autor indica que la numeracion de versiones de esta rama es independiente de la rama principal.
- **Fronteras de seguridad**: la alineacion de seguridad del modelo es independiente de la de Qwen; los filtros de rechazo pueden diferir de los de la version original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del Preview-KO1.0: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit
- MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit
- MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB
- Linea principal BF16 (AnyuLabsEdition1.0): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Canary-KO-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
