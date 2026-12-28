# closestfriend/brie-v3-qwen3-8b-merged

## Resumen

Brie v3 Qwen3 8B merged es una distribucion experimental de pesos fusionados (merged) en `bfloat16` que combina el modelo base Qwen/Qwen3-8B con el adaptador fuente Brie v3 del mismo autor (closestfriend). El resultado es un modelo de generacion de texto conversacional que puede cargarse directamente en Transformers sin necesidad de adjuntar un adaptador PEFT por separado.

El modelo deriva de Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. El autor lo posiciona como una rama experimental de la familia Brie, destinada a inferencia independiente y utilizada por su demo de chat en vivo. No se trata de un experimento de entrenamiento adicional, sino del empaquetado de la linea de adaptadores para servir el modelo de forma autonoma.

Su relevancia es limitada: se trata de un lanzamiento experimental con pocas descargas y sin documentacion tecnica detallada sobre el proceso de fusion, datos de entrenamiento o evaluacion. La informacion disponible publica no permite atribuirle resultados de evaluacion de Qwen2.5 ni de Qwen3, y la licencia no esta declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El repositorio contiene pesos en `bfloat16` obtenidos de fusionar el modelo base Qwen/Qwen3-8B con el adaptador fuente Brie v3 (closestfriend/brie-v3-qwen3-8b). Se trata, por tanto, de un fine-tune mediante SFT cuyo adaptador se ha fusionado con los pesos base para producir un checkpoint autonomo que carga directamente en Transformers sin PEFT.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta ninguna innovacion tecnica especifica introducida por la fusion. El autor indica explicitamente que no es un experimento de entrenamiento adicional y que los resultados de evaluacion publicados para Qwen2.5 no deben atribuirse a esta rama.

## Capacidades

- Generacion de texto conversacional en ingles segun la naturaleza del tag "conversational" (idiomas no declarados formalmente).
- Hereda las capacidades base del transformer Qwen3-8B, aunque no se documenta su comportamiento tras el fine-tune.
- Modo "thinking" o etiquetas think: no confirmado en la informacion disponible; las capacidades de razonamiento, codigo y matematicas dependen del fine-tune, que no se describe.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponible.
- Capacidad especial: distribucion standalone para servir el modelo en Transformers sin adaptador PEFT, orientada a una demo de chat en vivo.

## Casos de uso

- Demo de chat conversacional: el autor despliega este modelo en un Space de Hugging Face para chat en vivo; es su proposito principal y esta listo para cargar sin PEFT.
- Prototipado de asistentes conversacionales: permite evaluar rapidamente el comportamiento del fine-tune Brie v3 sin gestionar adaptadores, ideal en entornos de laboratorio.
- Servicio de inferencia standalone con vLLM o TGI: los pesos fusionados en bfloat16 son compatibles con endpoints de text-generation-inference segun los metadatos del Hub.
- Investigacion sobre fusion de adaptadores: sirve como referencia para comparar el comportamiento de un checkpoint fusionado frente al adaptador original en PEFT.
- Integracion en pipelines de generacion de texto en Transformers: cualquier flujo que espera un `AutoModelForCausalLM` estandar puede consumirlo directamente.
- Evaluacion comparativa de ramas experimentales: util como linea base dentro de la familia Brie para medir el impacto de iteraciones del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente de que los resultados de evaluacion publicados de Qwen2.5 no deben atribuirse a esta distribucion.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB de pesos, lo que implica del orden de 18-20 GB de VRAM con espacio para el contexto y los estados de atencion.
- Cuantizacion a 8 bits o 4 bits (no publicada por el autor): reduciria el requisito a entorno a 8-10 GB y 4-6 GB respectivamente, aunque no hay archivos GGUF ni cuantizados en el repositorio.
- GPU recomendadas: A100 40GB, H100, L40S o cualquier GPU con 24 GB o mas para bfloat16 sin cuantizar.
- GPU consumer: posible en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB (RTX 4080) seria necesario cuantizar, lo que no esta disponible.
- Opciones de despliegue: Transformers y TGI segun los tags del Hub; vLLM y llama.cpp son compatibles con el formato en principio, pero no estan documentados por el autor ni se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Brie v3 Qwen3 8B merged | 8,19B | no disponible | no disponible | Hugging Face, experimental |
| Qwen/Qwen3-8B (base) | ~8,2B | no disponible | no disponible en esta ficha | Hugging Face, ampliamente usado |
| closestfriend/brie-v3-qwen3-8b (adaptador) | adaptador sobre 8,2B | no disponible | no disponible | Hugging Face, requiere PEFT |

No se dispone de datos de rendimiento comparado por la ausencia de benchmarks publicados para esta distribucion.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si permite uso comercial; es un riesgo legal relevante antes de llevarlo a produccion.
- Rama experimental: el autor la describe como experimental y advierte de que no debe atribuirseles resultados de evaluacion de Qwen2.5.
- Ausencia total de benchmarks y de documentacion de entrenamiento: no hay garantias sobre calidad, alineacion ni sesgos.
- El fine-tune Brie v3 puede haber degradado capacidades del modelo base (codigo, razonamiento, tool calling) sin que exista evaluacion publicada.
- Riesgo de alucinacion inherente a un modelo de 8B sin datos de verificacion publicados.
- Idiomas soportados sin declarar; no se recomienda asumir un buen rendimiento en castellano o multilenguaje sin pruebas propias.
- Proyecto de baja adopcion (105 descargas, 0 likes): soporte y mantenimiento inciertos.
- No hay archivos cuantizados en el repositorio, lo que dificulta el despliegue en hardware consumer sin cuantizar a mano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/closestfriend/brie-v3-qwen3-8b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador fuente Brie v3: https://huggingface.co/closestfriend/brie-v3-qwen3-8b
- Demo en vivo: https://huggingface.co/spaces/closestfriend/brie-v3-demo
