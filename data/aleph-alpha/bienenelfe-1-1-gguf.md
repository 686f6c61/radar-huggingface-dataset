# Aleph-Alpha/Bienenelfe-1.1-GGUF

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha, orientado a razonamiento y conversacion en aleman e ingles. Con 75.112.665.344 parametros totales, se distribuye bajo licencia Apache 2.0, lo que lo hace atractivo tanto para investigacion como para uso comercial sin restricciones adicionales. Esta ficha cubre especificamente la variante cuantizada en formato GGUF, publicada para su uso con llama.cpp.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo de gran tamano en hardware mas modesto mediante cuantizacion, manteniendo una calidad cercana al modelo original. El autor publica una tabla de degradacion por cuantizacion que documenta la perdida de rendimiento en las evaluaciones agregadas en ingles y aleman (Overall EN y Overall DE), lo que facilita elegir el compromiso adecuado entre VRAM y calidad.

El modelo esta pensado para generacion de texto conversacional y razonamiento multi-paso. Al ser un MoE, activa solo una fraccion de sus parametros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano total. La model card remite al modelo base para capacidades, entrenamiento y limitaciones detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer |
| Parametros totales | 75.112.665.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2.25 bpw, GSQ-RCO 2.00 bpw, GSQ-RCO 1.75 bpw |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 416,3 GB) |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un modelo de mezcla de expertos (MoE) construido sobre una arquitectura transformer. El dato disponible confirma 75.112.665.344 parametros totales, aunque no se especifica el numero de parametros activos por token ni la configuracion exacta de expertos. La model card de esta variante GGUF no incluye detalles sobre el dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite al modelo base.

La innovacion tecnica destacable de esta publicacion es el conjunto de cuantizaciones, que incluye metodos estandar de llama.cpp (Q8_0 hasta Q3_K_M) y variantes GSQ-RCO de 2,25, 2,00 y 1,75 bits por peso, orientadas a reducir aun mas el espacio en memoria. La tabla de calidad documenta la variacion en las metricas Overall (EN) y Overall (DE) respecto al modelo sin cuantizar, con desviaciones que van desde −0,3 puntos en Q8_0 hasta −2,6 puntos en GSQ-RCO 2,25 bpw en la evaluacion agregada mostrada.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento multi-paso (el autor lo describe como modelo de razonamiento).
- Capacidades multilingues limitadas a aleman e ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Uso con llama.cpp mediante llama-server.
- Capacidades de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional en aleman: el modelo puede gestionar dialogos multi-turno en aleman con calidad cercana al original usando Q8_0 o Q6_K, adecuado para chatbots de atencion al cliente en el mercado germanoparlante.
- Razonamiento documental en ingles: para tareas de analisis y sintesis de textos tecnicos, empleando Q5_K_M como equilibrio entre calidad y VRAM.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en hardware de gama alta para prototipado y evaluacion interna.
- Investigacion sobre cuantizacion: la tabla de degradacion por cuantizacion permite estudiar el impacto de GSQ-RCO frente a metodos estandar en un MoE de 75B.
- Generacion de texto bilingue de-al: util para traduccion asistida o redaccion bilingue dentro de pipelines que ya usan llama.cpp.
- Experimentacion local con llama.cpp: integracion en entornos de desarrollo que requieren inferencia offline sin dependencia de APIs externas.

## Benchmarks y rendimiento

La model card publica la metrica agregada "Overall" (EN y DE) del modelo sin cuantizar y la variacion de cada cuantizacion respecto a ella. No se detallan benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Bienenelfe 1.1 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Q4_0 | IQ4_XS | Q3_K_M | GSQ-RCO 2.25 | GSQ-RCO 2.00 | GSQ-RCO 1.75 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Overall | 73,2 | −0,3 | +0,3 | +0,1 | −0,7 | −0,2 | −0,4 | −1,2 | −2,6 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Q8_0 requiere aproximadamente el tamano completo de los pesos en 8 bits; las variantes GSQ-RCO de 1,75-2,25 bpw reducen sustancialmente el espacio frente a Q4_K_M.
- El autor recomienda no ejecutar el modelo solo en CPU.
- GPU recomendadas: no especificadas en la informacion; por el tamano del modelo, se requieren GPUs de alta capacidad de memoria (A100, H100 o equivalentes) o configuraciones multi-GPU para cuantizaciones altas.
- Cabe en GPU consumer: probablemente solo las cuantizaciones mas bajas (GSQ-RCO 1,75-2,25 bpw) en GPUs con gran memoria unificada o VRAM; no confirmado en la informacion.
- Opciones de despliegue: llama.cpp (llama-server). Requiere compilar desde el PR ggml-org/llama.cpp#32891 hasta que se fusione.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos alternativos en la informacion disponible. Como referencia de categoria, se trata de un MoE de aproximadamente 75B parametros totales con licencia Apache 2.0 y soporte exclusivo de aleman e ingles; la comparacion con otros MoE de tamano similar requeriria datos de benchmarks y parametros activos que no estan disponibles.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta variante.
- La cuantizacion introduce degradacion de calidad medible: hasta −2,6 puntos en Overall para GSQ-RCO 2,25 bpw y −1,2 en Q3_K_M.
- llama.cpp no puede cargar el modelo hasta que se fusione el PR ggml-org/llama.cpp#32891; es necesario compilar desde esa rama.
- No se recomienda ejecucion solo en CPU.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog post: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
