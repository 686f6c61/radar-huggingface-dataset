# akshayjoshi999/hom-extract-4b-n1

## Resumen

hom-extract-4b-n1 es un modelo de extracción de información estructurada desarrollado por akshayjoshi999 como entrada para la competición System One Extraction Challenge (Bengaluru, 13 de diciembre de 2026). Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B mediante una única pasada de LoRA SFT, posteriormente fusionada en los pesos del modelo base. Su propósito es convertir entradas multimodales (texto e imagen) en salidas JSON estrictamente conformes a un esquema, orientadas a la extracción de datos aritméticos.

El modelo cuenta con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y hereda la arquitectura y la ventana de contexto del Qwen3.5-4B, que según la configuración de servicio de vLLM soporta hasta 262.144 tokens. Es relevante en el nicho de pipelines de extracción de datos donde la salida debe ser validable contra un JSON Schema, ya que el autor lo ha entrenado y configurado específicamente para ese flujo con decodificación greedy y temperatura 0.

La información publicada es muy escasa: no hay datos de benchmarks, idiomas declarados ni documentación sobre sesgos. La ficha se completa con los datos disponibles y marca explícitamente como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); tipo exacto de atención y capas no disponible |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la configuración de servicio vLLM indicada por el autor) |
| Tipos de cuantizacion | fp8 mencionado para vLLM; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada en los pesos base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplica un único pase de ajuste supervisado (SFT) con LoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4 y 44 actualizaciones sobre lotes de 16 registros. Los adaptadores LoRA se fusionan posteriormente en los pesos del modelo base, de modo que el artefacto distribuido es un modelo denso estándar en safetensors, sin necesidad de cargar adaptadores separados.

Los datos de entrenamiento consisten en 700 registros sintéticos de extracción aritmética generados por un generador de código determinista. El autor indica explícitamente que no se usaron datos de SOB ni objetivos escritos por un LLM. No se documenta el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. Como innovación operativa, el modelo conserva los pesos MTP (multi-token prediction) del base, lo que permite activar decodificación especulativa en vLLM con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` para reducir latencia.

## Capacidades

- Extracción de información estructurada: genera JSON conforme a un esquema estricto mediante `response_format` = `json_schema` en la API compatible con OpenAI.
- Procesamiento multimodal texto-imagen: el pipeline declarado es image-text-to-text, por lo que acepta entradas con imágenes además de texto.
- Extracción aritmética: el entrenamiento se centró en registros de extracción aritmética, por lo que su especialidad declarada es ese dominio concreto.
- Modo de razonamiento opcional: el chat template mantiene el pensamiento desactivado salvo que se pase `enable_thinking` como true.
- Decodificación determinista: configuración greedy con temperatura 0, adecuada para salidas reproducibles.
- Tool calling y function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.

## Casos de uso

- Extracción de campos numéricos de documentos: el modelo recibe texto o imagen de un documento y devuelve un JSON validable contra un esquema, lo que permite integrarlo en pipelines de digitalización donde la salida debe ser parseable sin post-procesado heurístico.
- Validación de salidas en producción: al usar `response_format` = `json_schema` en modo estricto con temperatura 0, las respuestas son deterministas y conformes al esquema, lo que simplifica el control de calidad y las pruebas de regresión.
- Procesamiento de formularios escaneados: gracias a su pipeline image-text-to-text puede tomar una imagen de formulario y extraer los valores aritméticos o numéricos relevantes en un JSON estructurado.
- Automatización de conciliación de datos: en flujos financieros o administrativos donde hay que extraer importes y totales de documentos, el modelo puede alimentar un sistema de conciliación con registros JSON normalizados.
- Prototipado rápido de extractores específicos: con un ajuste LoRA de solo 44 actualizaciones, sirve como referencia para equipos que quieran replicar el enfoque de SFT ligero sobre un modelo base de 4B para su propio dominio de extracción.
- Despliegue de bajo coste en vLLM: con 4,66 mil millones de parámetros y cuantización fp8, puede servirse en una GPU única con la API compatible con OpenAI, integrándose en servicios existentes sin cambiar el cliente.
- Evaluación comparativa de esquemas JSON: útil como baseline en competiciones o pruebas internas de extracción estructurada, dado que su configuración de decodificación y su formato de salida están fijados y documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 4,66 mil millones de parámetros ocupan aproximadamente 9,3 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM contando caché KV. Con cuantización fp8, los pesos bajan a unos 4,7 GB y el requisito total ronda los 6-8 GB, dependiendo de la longitud de contexto.
- GPU recomendadas: A100, H100 o L40S para servicio en producción con contexto largo; RTX 4090 (24 GB) para fp16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con fp8, potencialmente en GPU de 8-12 GB para contextos cortos.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--max-model-len 262144`; también se menciona `--quantization fp8` y decodificación especulativa MTP con 3 tokens especulativos. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hom-extract-4b-n1 | 4,66 mil millones | 262.144 tokens (según configuración vLLM) | Extracción estructurada JSON multimodal sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4 mil millones (según nombre) | no disponible en la información | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Alternativas de extracción estructurada de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy acotado: solo 700 registros sintéticos de extracción aritmética y 44 actualizaciones, lo que limita la generalización fuera de ese dominio.
- Riesgo de sobreajuste al formato: el modelo está entrenado para un esquema JSON concreto; esquemas distintos pueden degradar la calidad de la salida.
- Idiomas no declarados: se desconoce el soporte multilingüe real y el comportamiento fuera del inglés.
- Sesgos: no hay documentación sobre sesgos del modelo base ni del ajuste.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad de la extracción; en dominios numéricos, un valor inventado puede propagarse silenciosamente si no se valida contra la fuente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-4B y sus condiciones de atribución.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Contexto largo: la ventana de 262.144 tokens se indica para vLLM, pero no se documenta el rendimiento real en contextos largos ni el coste de memoria asociado.
- Modo de pensamiento: si se activa `enable_thinking`, el comportamiento de la salida JSON puede cambiar y romper el esquema si no se gestiona adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayjoshi999/hom-extract-4b-n1
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de vLLM (servicio recomendado por el autor): https://github.com/vllm-project/vllm
