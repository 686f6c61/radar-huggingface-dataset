# mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF es una cuantizacion estatica en formato GGUF del modelo base MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft, publicado por el usuario luftboud y convertido a GGUF por mradermacher. Se trata de un ajuste fino de Gemma 3 4B IT orientado a matematicas escolares en ucraniano. El repositorio lo mantiene mradermacher, un perfil conocido en Hugging Face por generar cuantizaciones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles.

El problema que aborda es el de ofrecer una version de bajo coste computacional de un modelo especializado en resolucion de problemas matematicos de nivel escolar en ucraniano, empaquetada en cuantizaciones que van desde 2 bits hasta 8 bits y FP16. Esto permite desplegar el modelo en hardware modesto, incluido CPU, algo inviable con los pesos originales en precision completa.

La relevancia es limitada pero concreta: el modelo base parte de Gemma 3 4B IT, una arquitectura transformer densa de Google con ventana de contexto amplia, y lo especializa en un dominio estrecho (matematicas escolares en ucraniano). El repositorio apenas tiene traccion (0 descargas, 0 likes en el momento de la consulta) y la informacion publicada es muy escasa, por lo que muchos parametros tecnicos deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 3 4B IT) |
| Parametros totales | 419.816.304 (segun safetensors del repo; discrepancia con la denominacion "4B" del modelo base, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B IT soporta contextos largos, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | FP16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el modelo base esta orientado a ucraniano por su ajuste fino en matematicas escolares) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Gemma 3 4B IT, un transformer denso con atencion por ventanas y componentes multimodales en su version original. El ajuste especifico, denominado "ukr-school-math-sft", sugiere un entrenamiento supervisado (SFT) sobre un dataset de problemas de matematicas escolares en ucraniano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La contribucion del repositorio que nos ocupa no es el entrenamiento, sino la cuantizacion. mradermacher aplica cuantizacion estatica post-entrenamiento (convert_type: hf, quantize_version: 2) generando un abanico de variantes K-quant e I-quant. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar, presumiblemente en ucraniano dado el nombre del ajuste.
- Razonamiento paso a paso sobre enunciados matematicos, si el ajuste fino preserva las capacidades del modelo base.
- Capacidades generales heredadas de Gemma 3 4B IT (conversacion, instrucciones), aunque el ajuste fino puede haberlas degradado parcialmente.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no confirmadas; el ajuste esta orientado a ucraniano.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en esta version cuantizada.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el modelo puede responder a enunciados de primaria y secundaria, explicando pasos intermedios. Adecuado por su especializacion y por el bajo coste de las cuantizaciones Q4/Q5.
- Despliegue en entornos educativos con hardware limitado: las variantes Q4_K_M y Q5_K_M caben en equipos de sobremesa sin GPU dedicada, permitiendo servir a alumnos en aulas con recursos modestos.
- Generacion de ejercicios y soluciones: util para profesores que necesiten borradores de problemas resueltos, siempre con revision humana.
- Prototipado rapido en llama.cpp u Ollama: al estar en GGUF, se puede integrar en pipelines locales de prueba sin infraestructura de GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir la degradacion de calidad frente al tamano en un dominio concreto (matematicas).
- Filtrado y clasificacion de contenido matematico: puede usarse para etiquetar o resolver lotes de ejercicios en un corpus ucraniano, con supervision posterior.
- Investigacion sobre ajuste fino especializado: sirve como caso de estudio de como un SFT narrow afecta a un modelo base pequeno y como se comporta tras cuantizacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun el tamano del repo (1,4 GB) y las cuantizaciones, la variante Q4_K_M rondaria 2,5-3 GB en memoria; FP16 requeriria aproximadamente 0,8-1 GB solo de pesos si se confirman los 419 M de parametros, aunque la denominacion "4B" del modelo base sugiere que el dato de safetensors puede ser parcial o erroneo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4/Q5; A100 o H100 no aportan ventaja significativa a este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque existen adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF | 419 M (segun safetensors) / base 4B | no disponible | no disponible | GGUF | Especializado en matematicas escolares en ucraniano |
| Gemma 3 4B IT (original) | 4B | contexto largo (segun model card oficial) | Gemma Terms | safetensors, GGUF | Modelo generalista multimodal de Google |
| Qwen2.5-Math-1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Especializado en matematicas, multilingue |
| Phi-3-mini (3,8B) | 3,8B | 4K-128K segun variante | MIT | safetensors, GGUF | Razonamiento generalista en modelos pequenos |

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Hay que remitirse al modelo base (Gemma Terms) y al autor original (luftboud).
- Existe una discrepancia entre la denominacion "4B" del modelo base y los 419.816.304 parametros reportados en safetensors; puede tratarse de un dato parcial o de un error de publicacion. Conviene verificar antes de planificar el despliegue.
- El ajuste fino estrecho en matematicas escolares en ucraniano puede degradar capacidades generales del modelo base (conversacion abierta, otros idiomas, codigo).
- Riesgo de alucinacion en pasos intermedios de razonamiento matematico, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Las cuantizaciones de 2 y 3 bits degradan notablemente la precision en tareas de calculo; para matematicas se recomienda Q5_K_M o superior.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria; usarlo en produccion requiere evaluacion propia.
- No se confirma soporte de tool calling ni de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft-GGUF
- Modelo base original: https://huggingface.co/luftboud/MamayLM-Gemma-3-4B-IT-v1.0-ukr-school-math-sft
- Perfil del cuantizador en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
