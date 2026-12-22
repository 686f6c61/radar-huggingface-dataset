# LiquidAI/LFM3-VL-2B-DSpark-GGUF

## Resumen

LFM3-VL-2B-DSpark-GGUF es la version cuantizada en formato GGUF del modelo borrador (draft model) DSpark de Liquid AI, disenado para acelerar la inferencia de LFM3-VL-2B mediante decodificacion especulativa. Lo desarrolla LiquidAI, empresa especializada en modelos eficientes para dispositivos de borde (edge), y se publica bajo la licencia LFM 1.0. El modelo base DSpark cuenta con 327.708.161 parametros en sus pesos completos y esta orientado a tareas de vision-lenguaje (pipeline image-text-to-text), incluyendo soporte de video.

Su relevancia actual radica en que permite ejecutar decodificacion especulativa en hardware con poca capacidad de computo, como los chips Apple M4, ofreciendo una alternativa al drafter DFlash2 cuando no se dispone de GPU de altas prestaciones. Al estar en GGUF, es compatible con llama.cpp y con el ecosistema de herramientas derivadas (Ollama, entre otras), lo que facilita su despliegue en entornos locales y de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa; arquitectura del modelo base no detallada en la informacion) |
| Parametros totales | 327.708.161 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (lfm1.0) |
| Formato de pesos | GGUF |
| Tamano del repo | 1.4 GB |
| Tamano por archivo | BF16: 664 MB; Q8_0: 357 MB; Q4_K_M: 200 MB |
| Modelo base | LiquidAI/LFM3-VL-2B-DSpark |
| Modelo al que asiste | LFM3-VL-2B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un drafter especializado (DSpark) para decodificacion especulativa, una tecnica en la que un modelo pequeno propone varios tokens candidatos que el modelo principal (LFM3-VL-2B) verifica en paralelo, reduciendo la latencia de generacion. La informacion disponible no detalla la arquitectura interna concreta (transformer, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion destacable es la propia especializacion del drafter para hardware con menor capacidad de computo, posicionandose como alternativa a LFM3-VL-2B-DFlash2 en dispositivos como Apple M4. La cuantizacion a GGUF (con variantes desde BF16 hasta Q4_0) permite adaptar el modelo a distintos presupuestos de memoria y computo manteniendo la funcion de borrador.

## Capacidades

- Generacion de texto y razonamiento como modelo borrador en pipelines de decodificacion especulativa.
- Soporte de vision y video (pipeline image-text-to-text), heredado del modelo base LFM3-VL-2B.
- Integracion con llama.cpp para acelerar la inferencia del modelo principal LFM3-VL-2B.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades conversacionales (tag conversational).
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso de agentes: no disponible.

## Casos de uso

- Aceleracion de inferencia local de LFM3-VL-2B: el modelo actua como borrador en un pipeline de decodificacion especulativa con llama.cpp, proponiendo tokens que el modelo principal verifica, lo que reduce la latencia en tareas de generacion de texto y vision.
- Despliegue en Apple M4 y otros dispositivos de borde: al ser una alternativa de menor coste computacional que DFlash2, permite usar decodificacion especulativa en portatiles y equipos sin GPU dedicada.
- Aplicaciones de vision-lenguaje en tiempo real: al acelerar la generacion del modelo principal, es adecuado para tareas de descripcion de imagenes o analisis de video donde la latencia es critica.
- Prototipado de asistentes multimodales en local: combinado con LFM3-VL-2B, permite construir asistentes que procesan imagen y texto sin depender de la nube.
- Optimizacion de costes en servidores modestos: con la variante Q4_K_M (200 MB) se puede desplegar el drafter en entornos con memoria limitada junto al modelo principal.
- Investigacion en tecnicas de decodificacion especulativa: sirve como referencia reproducible para estudiar el impacto de distintos drafters y cuantizaciones en el throughput y la calidad de la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,2 GB en Q4_K_M, 0,36 GB en Q8_0 y 0,66 GB en BF16, a los que se suma la memoria del modelo principal LFM3-VL-2B.
- GPU recomendadas: no se especifican; el modelo esta orientado a dispositivos con poco computo, como Apple M4.
- Cabe en GPU consumer: si, dado su tamano reducido (200-664 MB segun cuantizacion), aunque el requisito real de VRAM vendra determinado por el modelo principal que acompana.
- Opciones de despliegue: llama.cpp (formato GGUF) y herramientas compatibles derivadas; el modelo base indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-DSpark-GGUF | 327.708.161 | no disponible | Drafter para decodificacion especulativa | LFM 1.0 | GGUF |
| LFM3-VL-2B-DFlash2-GGUF | no disponible | no disponible | Drafter alternativo para decodificacion especulativa | LFM 1.0 (presumible, no confirmado) | GGUF |
| LFM3-VL-2B | no disponible | no disponible | Modelo principal vision-lenguaje | LFM 1.0 (presumible, no confirmado) | no disponible |

La comparativa detallada con modelos de terceros de la misma categoria (drafters para decodificacion especulativa) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un borrador y no esta pensado para usarse de forma autonoma; su utilidad depende de emparejarlo con el modelo principal LFM3-VL-2B.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia LFM 1.0 es una licencia "other" con terminos propios; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El numero de descargas registrado es 0 en el momento de la consulta, por lo que la validacion comunitaria es todavia escasa.
- La informacion sobre arquitectura, entrenamiento y rendimiento es limitada; conviene consultar la model card del modelo base DSpark para detalles adicionales.
- Al ser un modelo cuantizado, la calidad de las propuestas del drafter puede degradarse en cuantizaciones agresivas (Q4_0, Q4_K_M) respecto a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark-GGUF
- Modelo base DSpark: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Modelo principal LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Drafter alternativo DFlash2 GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2-GGUF
- Documentacion de decodificacion especulativa: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm3-dflash2
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
- Referencia arXiv: 2612.00514
