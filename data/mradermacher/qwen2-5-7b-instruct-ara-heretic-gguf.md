# mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-GGUF

## Resumen

Qwen2.5-7B-Instruct-ARA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-7B-Instruct-ARA-heretic, un derivado de Qwen2.5-7B-Instruct al que se le ha aplicado una tecnica de eliminacion de rechazos (refusal removal) conocida como abliteration o heretic. El trabajo de cuantizacion lo firma mradermacher, un prolífico distribuidor de cuantizaciones GGUF para llama.cpp. El modelo base original es Qwen2.5-7B-Instruct, desarrollado por Alibaba Qwen.

El modelo resuelve el problema de los rechazos sistematicos en modelos alineados: al eliminar la direccion de activacion asociada al comportamiento de negativa, el modelo responde a peticiones que el modelo original rechazaria. Esta orientado explicitamente a investigacion en seguridad de IA, red-teaming y evaluacion, segun la model card del autor del modelo base.

La relevancia practica de esta ficha radica en que ofrece un conjunto de cuantizaciones estaticas (de Q2_K a f16) listas para usar con llama.cpp y compatibles con endpoints, lo que permite desplegar el modelo en hardware modesto. El modelo tiene 7.615.616.512 parametros (7,6 mil millones) y hereda la arquitectura y el contexto de Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por ventanas deslizantes en algunas capas, RoPE y normalizacion RMSNorm, entrenado por Alibaba Qwen. Sobre ese modelo, richardyoung aplico una tecnica de abliteration (marcada como heretic en los tags) que identifica y resta la direccion de activacion responsable del comportamiento de rechazo, dando lugar a un modelo "uncensored" o "decensored". No se dispone de informacion sobre el dataset exacto, el numero de tokens de entrenamiento adicional ni si hubo RLHF o DPO en esta variante concreta.

La aportacion de mradermacher es la cuantizacion estatica a GGUF (quantize_version 2, convert_type hf, output_tensor_quantised 1), reproducible y documentada. Existe ademas un repositorio paralelo con cuantizaciones ponderadas/imatrix (i1-GGUF). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y matematicas de nivel medio, propio de un modelo de 7B.
- Generacion de codigo, con soporte para lenguajes habituales.
- Respuestas a peticiones que el modelo alineado original rechazaria (comportamiento decensored/abliterated).
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explicitamente en esta ficha).
- Capacidades multilingues limitadas al ingles segun la model card (aunque Qwen2.5 soporta mas idiomas, aqui solo se declara en).
- Sin capacidades de vision ni audio.
- Sin modo thinking explicito declarado.

## Casos de uso

- Investigacion en seguridad de IA: evaluar como un modelo sin rechazos responde a prompts adversarios y comparar con el modelo alineado para medir la eficacia de la abliteration.
- Red-teaming de sistemas: usar el modelo como generador de ataques o prompts maliciosos controlados en entornos de laboratorio para probar defensas.
- Evaluacion de robustez de filtros: comprobar si los clasificadores de contenido de produccion detectan salidas de un modelo decensored.
- Experimentacion personal en hardware de consumo: las cuantizaciones Q4_K_M (4,8 GB) y Q5_K_M (5,5 GB) caben en GPUs consumer de 8 GB, permitiendo probar el modelo en local con llama.cpp u Ollama.
- Docencia y cursos: ilustrar el fenomeno de la abliteration y sus implicaciones eticas en asignaturas de alineamiento.
- Pruebas de pipelines de inferencia GGUF: validar el rendimiento de llama.cpp, Ollama o servidores compatibles con endpoints antes de desplegar modelos mayores.
- Analisis de sesgos y comportamientos: estudiar que tipo de contenido emerge cuando se elimina la capa de rechazo y documentar los riesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF y overhead de contexto):
  - Q2_K: ~3,1 GB de pesos, ~4 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~4,8 GB de pesos, ~6 GB de VRAM total.
  - Q5_K_M: ~5,5 GB de pesos, ~7 GB de VRAM total.
  - Q6_K: ~6,4 GB de pesos, ~8 GB de VRAM total.
  - Q8_0: ~8,2 GB de pesos, ~10 GB de VRAM total.
  - f16: ~15,3 GB de pesos, ~17 GB de VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU consumer: si, desde una GTX 1660 6 GB con Q3_K_M o Q4_K_S, y con holgura en RTX 3060 12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con endpoints (el tag endpoints_compatible lo indica), y en formato safetensors con transformers y vLLM/TGI usando el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-ARA-heretic-GGUF (este) | 7,6 B | no disponible | apache-2.0 | GGUF | Decensored, cuantizado por mradermacher |
| Qwen2.5-7B-Instruct (original) | 7,6 B | hasta 131.072 tokens (segun Qwen) | apache-2.0 | safetensors, GGUF | Alineado, con rechazos |
| richardyoung/Qwen2.5-7B-Instruct-ARA-heretic | 7,6 B | no disponible | apache-2.0 | safetensors | Modelo base decensored, acceso con gating |
| Otras variantes abliterated de Qwen2.5-7B | 7,6 B | variable | variable | safetensors, GGUF | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo decensored: elimina los rechazos, por lo que puede generar contenido danino, ilegal o inseguro. No debe desplegarse en produccion orientada al publico sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la perdida de calidad de las cuantizaciones bajas (Q2_K, Q3_K_S).
- La model card del modelo base exige gating y declara uso previsto exclusivamente para investigacion en seguridad de IA, red-teaming, docencia y experimentacion personal.
- Licencia apache-2.0 en el modelo, pero el autor del modelo base solicita citacion y uso responsable; conviene revisar los terminos del modelo base.
- Idiomas declarados: solo en; el rendimiento en castellano no esta garantizado.
- No hay benchmarks publicados que permitan estimar la degradacion respecto al modelo original.
- Las cuantizaciones Q3_K_M y Q2_K degradan notablemente la calidad; se recomienda Q4_K_M o superior.
- El tag openrail++ aparece en la model card pero la licencia declarada es apache-2.0; conviene verificar los terminos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-ARA-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-ARA-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-7B-Instruct-ARA-heretic-GGUF
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
