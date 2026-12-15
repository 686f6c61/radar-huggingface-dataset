# esdx10/Huihui-GLM-5.3-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-abliterated-GGUF es una version "abliterated" (sin filtros de seguridad) del modelo zai-org/GLM-5.3, publicada por el usuario esdx10 en Hugging Face y atribuida en la model card a huihui-ai. El proceso de abliteracion se realizo integramente sobre el modelo en formato GGUF de llama.cpp, sin usar Transformers, aplicando la tecnica de vector de direccion de rechazo (cvector-generator) para eliminar la direccion de negativa en las capas de atencion y en las capas de expertos.

El modelo base GLM-5.3 es un transformer de gran escala con aproximadamente 753.864.139.008 parametros totales (unos 754 mil millones), lo que lo situa en la categoria de modelos frontera. El repositorio pesa 216,7 GB e incluye parches de abliteracion en lugar de pesos cuantizados completos: el usuario debe descargar los GGUF originales de unsloth/GLM-5.3-GGUF y aplicar el parche correspondiente con un script en Python.

Es relevante porque permite obtener una variante sin censura de un modelo de 754B en cuantizaciones muy agresivas (UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL) que pueden ejecutarse con llama.cpp en hardware de gama alta, con control granular sobre que capas y expertos se abliteran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base GLM-5.3; detalles internos no disponibles) |
| Parametros totales | 753.864.139.008 (aprox. 754B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF: UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL (via parche sobre unsloth/GLM-5.3-GGUF) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (parches de abliteracion; pesos base en safetensors/GGUF de unsloth) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3 es un transformer de aproximadamente 754B parametros. La model card no proporciona detalles sobre la arquitectura interna (atencion, MoE, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base.

La innovacion de esta ficha reside en el proceso de abliteracion: se utilizo el generador de vectores de llama.cpp (cvector-generator) para calcular direcciones de rechazo y aplicarlas sobre los pesos GGUF. El parche permite abliterar entre las capas 0 y 77 (--start-layer 0 --end-layer 77) y controlar el nivel de ablacion de expertos con --ablate-experts (valores 0, 1 o 2). El valor 0 ablitera solo attn_output con avisos; el 1 ablitera attn_output y ffn_down_shexp con menos avisos; el 2 ablitera tambien ffn_down_exps sin avisos, pero requiere el parche grande de 102,23 GB. El parche pequeno (6,45 GB) solo soporta valores 0 y 1.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base GLM-5.3, aunque no se detallan en la model card).
- Ventana de contexto de 262.144 tokens, adecuada para tareas de contexto largo.
- Ejecucion local con llama.cpp en cuantizaciones de 1 a 2 bits (UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL).
- Control granular de la ablacion por capas y expertos para ajustar el equilibrio entre censura eliminada y calidad.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion en un modelo de 754B, comparando respuestas con y sin ablacion en capas y expertos concretos, lo que resulta util para analizar direcciones de rechazo.
- Evaluacion de robustez de filtros: investigadores pueden medir hasta que punto la eliminacion de la direccion de negativa afecta a la calidad general y a la coherencia en tareas de razonamiento.
- Generacion creativa sin restricciones en entornos controlados: escritura de ficcion o guiones que requieren contenido sensible, siempre en un entorno de investigacion y con revision manual.
- Pruebas de red teaming: el modelo sirve como objetivo para evaluar clasificadores de contenido y sistemas de moderacion, ya que produce respuestas que los modelos alineados rechazan.
- Experimentos de cuantizacion extrema: al ofrecer cuantizaciones UD-IQ1_S e IQ2, permite estudiar la degradacion de calidad de un modelo de 754B en 1-2 bits y comparar con el modelo base.
- Despliegue local en hardware de gama alta: con llama.cpp y cuantizaciones de 1-2 bits, el modelo puede ejecutarse en estaciones con gran cantidad de VRAM o RAM para tareas de generacion de texto en ingles y chino.
- Analisis de sesgos y contenido toxico: util para generar corpus de ejemplos que alimenten estudios sobre sesgos en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 216,7 GB, pero los pesos finales dependen de la cuantizacion elegida (UD-IQ1_S, UD-IQ1_M, UD-IQ2_M o UD-Q2_K_XL) y del parche aplicado (6,45 GB o 102,23 GB).
- GPU recomendadas: no disponible. Por el tamano del modelo (754B) y las cuantizaciones de 1-2 bits, se requiere hardware de gama alta con gran capacidad de VRAM o RAM (multi-GPU o configuraciones con memoria unificada).
- Cabe en consumer GPU: no disponible; con 754B parametros y cuantizaciones de 1-2 bits, es improbable que quepa en una GPU de consumo individual.
- Opciones de despliegue: llama.cpp (recomendado en la model card, con llama-cli y -c 262144). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-GLM-5.3-abliterated-GGUF | 754B | 262.144 | MIT | GGUF via parche sobre unsloth/GLM-5.3-GGUF |
| zai-org/GLM-5.3 (base) | 754B | no disponible | no disponible | Hugging Face |
| unsloth/GLM-5.3-GGUF | 754B | no disponible | no disponible | Hugging Face (GGUF cuantizado) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- El usuario es responsable del cumplimiento legal y etico; el contenido generado puede conllevar riesgos legales.
- Se recomienda su uso en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se aconseja monitorizar las salidas en tiempo real y realizar revisiones manuales.
- No hay garantias de seguridad por defecto; huihui.ai no asume responsabilidad por las consecuencias de su uso.
- La cuantizacion a 1-2 bits puede degradar la calidad respecto al modelo base.
- Solo se documentan idiomas en y zh; el rendimiento en otros idiomas no esta verificado.
- El proceso requiere aplicar un parche manual con un script de Python; no se proporcionan pesos ya parcheados.

## Enlaces

- Hugging Face: https://huggingface.co/esdx10/Huihui-GLM-5.3-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- GGUF de unsloth: https://huggingface.co/unsloth/GLM-5.3-GGUF
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF
- cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
