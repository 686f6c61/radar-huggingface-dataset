# BLCNYY/BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit

## Resumen

BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit es una cuantizacion en 4 bits en formato MLX del modelo BILGEM-AI/Bilge-gemma3-27b-translate, una adaptacion de Gemma 3 de 27.000 millones de parametros orientada a traduccion y generacion de texto conversacional entre turco e ingles. Lo publica el usuario BLCNYY en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante el framework MLX.

El modelo hereda la arquitectura Gemma 3 (transformer decoder-only) y la licencia Gemma, con acceso restringido que exige aceptar condiciones en Hugging Face. Su relevancia practica radica en que permite desplegar localmente en equipos Mac un modelo de traduccion turco-ingles de gran tamano reduciendo el peso a 4 bits, lo que facilita la inferencia en hardware de consumo con memoria unificada.

La informacion publica disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni configuraciones de cuantizacion especificas mas alla del etiquetado como 4-bit MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits en formato MLX de BILGEM-AI/Bilge-gemma3-27b-translate, que a su vez deriva de la familia Gemma 3 de Google. La arquitectura subyacente es un transformer decoder-only con atencion por ventana deslizante y atencion global intercalada, caracteristica de Gemma 3. El modelo base esta especializado en traduccion y generacion de texto conversacional entre turco e ingles.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste fino (SFT, RLHF, DPO) ni innovaciones tecnicas especificas de la adaptacion BILGEM. La cuantizacion MLX a 4 bits reduce el peso del repositorio a 15,2 GB, lo que sugiere una compresion aproximadamente cuatro veces menor que los pesos en precision completa.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Traduccion bidireccional turco-ingles.
- Razonamiento y comprension de contexto conversacional multi-turno (heredado de Gemma 3).
- Generacion de codigo y matematicas basicas (capacidad general de Gemma 3, no verificada especificamente en esta adaptacion).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de vision o audio en esta ficha.
- Capacidades multilingues limitadas a los idiomas declarados: turco e ingles.

## Casos de uso

- Traduccion local en Mac: ejecutar traduccion turco-ingles en equipos Apple Silicon sin conexion a la nube, aprovechando el formato MLX y el peso reducido a 4 bits.
- Atencion al cliente bilingue turco-ingles: gestionar conversaciones multi-turno en ambos idiomas en entornos donde la privacidad de los datos exige inferencia local.
- Prototipado de aplicaciones de traduccion en desarrollo: validar pipelines de traduccion automatica en un portatil con memoria unificada antes de desplegar en servidores.
- Generacion de contenido editorial en turco: redactar y revisar textos en turco con apoyo de traduccion al ingles para equipos editoriales bilingues.
- Investigacion sobre cuantizacion MLX: estudiar el impacto de la cuantizacion 4-bit en la calidad de traduccion de un modelo de 27B en Apple Silicon.
- Asistentes conversacionales de nicho: desplegar un chatbot especializado en turco para comunidades o empresas que operan principalmente en ese idioma.
- Evaluacion comparativa de modelos cuantizados: usar esta version como referencia para comparar calidad frente a pesos en precision completa o cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 15,2 GB en pesos 4-bit; se recomienda al menos 18-20 GB de memoria unificada para inferencia con overhead de contexto y cache KV.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o mas). No esta disenado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada; no en tarjetas NVIDIA de consumo sin reconversion a otro formato.
- Opciones de despliegue: MLX (mlx-lm) en macOS; para otros entornos seria necesario reconvertir los pesos a safetensors estandar o GGUF, lo cual no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit | 27B | no disponible | Gemma | MLX 4-bit | Gated en HF |
| BILGEM-AI/Bilge-gemma3-27b-translate | 27B | no disponible | Gemma | safetensors | HF (modelo base) |
| Gemma 3 27B (Google) | 27B | 128K (segun documentacion de Gemma 3) | Gemma | safetensors, GGUF | Publico en HF |
| Modelos de traduccion turco-ingles de menor tamano | no disponible | no disponible | variable | variable | variable |

La comparativa se limita a los datos disponibles; no se han encontrado benchmarks que permitan comparar el rendimiento de traduccion frente a alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Gemma antes de cualquier despliegue en produccion.
- Idiomas limitados: solo turco e ingles declarados; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de gran tamano, puede producir traducciones o contenido incorrecto, especialmente en dominios tecnicos o terminologia especializada.
- Cuantizacion 4-bit: la compresion puede degradar la calidad de traduccion respecto a los pesos originales; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Especifico de Apple Silicon: el formato MLX no es portable directamente a entornos Linux/NVIDIA sin conversion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la informacion disponible.
- Recuento de parametros no verificado: el tamano de 27B se infiere del nombre del modelo base, no de un recuento verificado en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/BLCNYY/BLCNYY-Bilge-gemma3-27B-translate-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Framework MLX: https://github.com/ml-explore/mlx
