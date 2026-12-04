# mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF

## Resumen

AfriqueQwen3.5-4B-ful-sft-v1-GGUF es una cuantizacion estatica en formato GGUF del modelo SaarAI/AfriqueQwen3.5-4B-ful-sft-v1, publicada por el usuario mradermacher. Se trata de un derivado de la familia Qwen3.5 afinado mediante SFT (supervised fine-tuning) por SaarAI, presumiblemente orientado a lenguas africanas o a un dominio especifico de esa region, aunque la model card original no esta incluida en la informacion disponible y no se detallan los datos de entrenamiento ni el idioma objetivo.

La relevancia de esta publicacion es practica: ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta F16, incluyendo variantes K-quant e IQ4_XS) para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama. El repositorio ocupa 1.0 GB y contiene los ficheros cuantizados del modelo original.

Un dato importante a tener en cuenta: el campo de parametros totales reportado por la plataforma (333.514.240, es decir, unos 333 millones) no concuerda con el nombre del modelo, que indica 4B. Esta discrepancia no se puede resolver con la informacion disponible y conviene verificarla antes de asumir cualquier cifra de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5, presumiblemente transformer) |
| Parametros totales | 333.514.240 segun metadatos de safetensors; el nombre indica 4B (discrepancia sin resolver) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original. Por el nombre se infiere que deriva de Qwen3.5, un transformer de la familia Qwen, y que ha sido sometido a un proceso de SFT (fine-tuning supervisado) por parte de SaarAI. El sufijo "ful-sft" sugiere un ajuste supervisado completo, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas posteriores de RLHF o DPO.

Respecto a esta publicacion concreta, la model card solo documenta el proceso de conversion y cuantizacion: se trata de cuantizaciones estaticas generadas a partir del modelo original en Hugging Face, con version de cuantizacion 2 y pesos de salida cuantizados. No hay informacion sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de la familia Qwen afinado por SFT, aunque no se documentan capacidades especificas.
- Razonamiento y codigo: no disponible; no hay evaluaciones ni descripciones en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el nombre sugiere orientacion a lenguas africanas, pero no se confirma.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU o GPU de gama media mediante llama.cpp, reduciendo el consumo de memoria frente al modelo original.
- Prototipado rapido de aplicaciones de texto: al estar en formato GGUF, se puede integrar en Ollama o llama.cpp para pruebas de generacion de texto sin infraestructura de GPU dedicada.
- Evaluacion de modelos afinados para lenguas africanas: util para investigadores que quieran comparar el comportamiento del SFT de SaarAI frente a otros modelos en tareas de esa region, aunque la falta de documentacion limita la interpretacion.
- Fine-tuning posterior o experimentacion: las versiones F16 y Q8_0 sirven como base para experimentos que requieran mayor fidelidad numerica.
- Educacion y demostraciones: el tamano reducido del repositorio (1.0 GB) facilita su uso en talleres o entornos docentes con hardware modesto.
- Integracion en pipelines de inferencia locales: mediante llama.cpp se puede incorporar en scripts de generacion por lotes para tareas de procesamiento de texto sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision debido a la discrepancia en el numero de parametros. Si el modelo real es de 4B, las cuantizaciones Q4_K_M requeririan aproximadamente 2,5-3 GB de memoria; si el modelo es de 333M, requeriria menos de 1 GB. No se puede confirmar.
- GPU recomendadas: no disponible; para cuantizaciones GGUF de este tamano, una RTX 3060 o superior seria suficiente en el escenario de 4B, pero es una estimacion no verificada.
- Cabe en GPU de consumo: probablemente si, en funcion del tamano real del modelo; sin confirmar.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base Qwen3.5-4B ni sobre alternativas comparables en la informacion proporcionada, y la discrepancia en el numero de parametros impide establecer una comparacion fiable.

## Limitaciones y advertencias

- Discrepancia critica en el numero de parametros: los metadatos indican 333 millones, mientras que el nombre del modelo indica 4B. Verificar antes de usar en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; consultar la licencia del modelo original (SaarAI/AfriqueQwen3.5-4B-ful-sft-v1) antes de desplegarlo.
- Idiomas no documentados: no se confirma que el modelo soporte castellano ni lenguas africanas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones publicadas no se puede acotar su magnitud.
- Sesgos: no documentados; un SFT sobre un dataset no especificado puede introducir sesgos desconocidos.
- Falta de benchmarks: no hay datos de rendimiento que permitan validar su calidad frente a alternativas.
- Model card original no incluida: se desconoce el proceso de entrenamiento, los datos y las limitaciones declaradas por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-ful-sft-v1-GGUF
- Modelo original: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-ful-sft-v1
