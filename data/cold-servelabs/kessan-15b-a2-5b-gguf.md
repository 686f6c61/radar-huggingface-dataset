# Cold-ServeLabs/Kessan-15B-A2.5B-GGUF

## Resumen

Kessan-15B-A2.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo Kessan-15B-A2.5B, un ajuste fino (LoRA) desarrollado por Cold-Serve Labs sobre el modelo base openbmb/MiniCPM5-15B-A2.5B. Cold-Serve Labs se presenta como un laboratorio de IA independiente de una sola persona. El modelo esta especializado en el analisis de informes financieros japoneses (有価証券報告書, expedientes EDINET) y en el analisis fundamental de acciones, con soporte para valoracion por descuento de flujos de caja (DCF) y calculo de activo neto corriente (NCAV).

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos, publicado bajo licencia Apache-2.0. Este repositorio concreto no contiene los pesos en safetensors, sino un unico archivo GGUF de 9,02 GiB (9,68 GB) con cuantizacion Q4_K_M hibrida, pensado para ejecutarse directamente en llama.cpp, LM Studio u Ollama sin necesidad de aplicar el adaptador LoRA por separado.

La relevancia de esta publicacion reside en su estrategia de fusion: en lugar de recuantizar de forma ingenua el modelo ajustado (lo que, segun el autor, destruye entre el 83 % y el 99,4 % del delta del LoRA), el autor fusiona en F16 unicamente los 168 tensores no expertos afectados por el LoRA (399,5 millones de parametros, el 2,6 % del total) y copia de forma identica a nivel de bit los 250 tensores restantes desde el GGUF oficial de OpenBMB. El resultado declarado es una retencion media del delta de 0,9990 (minima de 0,9911).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base MiniCPM5-15B-A2.5B |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B (aproximado, segun denominacion del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M hibrida (tensores LoRA fusionados en F16; tensores no afectados copiados bit-identicos desde el Q4_K_M oficial de OpenBMB) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (un unico archivo: Kessan-15B-A2.5B-Q4_K_M.gguf) |
| Tamano del archivo | 9,02 GiB (9,68 GB) |
| SHA-256 del archivo | cf1e1bfb296890a33ba03705667886b762f1b9eb1bc4f8a7f9c7a6344403ac34 |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Tipo de ajuste | LoRA (168 tensores no expertos, 399,5M parametros, 2,6 % del total) |
| Version minima de llama.cpp | b12847 o superior |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer con arquitectura de mezcla de expertos: 15B parametros totales de los cuales aproximadamente 2,5B se activan por token. El ajuste fino Kessan se aplico como un LoRA que afecta exclusivamente a 168 tensores no expertos (capas densas, atencion y proyecciones asociadas), sumando 399,5 millones de parametros, es decir, el 2,6 % del total del modelo. Los 250 tensores restantes (expertos MoE, embeddings, normalizaciones y capa de salida) no fueron modificados por el entrenamiento.

El conjunto de datos de entrenamiento es Cold-ServeLabs/Kessan-EDINET-Quant-SFT, descrito como 1.060 filas verificadas mediante scripts de Python en un entorno de sala limpia (clean-room), orientadas a la extraccion y el razonamiento sobre datos financieros de expedientes EDINET. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion hibrida. El autor midio la preservacion del delta del LoRA mediante el coseno entre la diferencia de pesos cuantizados y el delta del LoRA (rho = cos(W_quant - W_base, dW_lora)), y concluyo que la recuantizacion ingenua en Q4_K o Q6_K degrada el delta hasta valores de rho entre 0,0057 y 0,1685, ya que la actualizacion relativa del LoRA (rel_d entre 0,002 y 0,013) es menor que el ruido de cuantizacion por bloques de 4 bits. Por ello fusiono los 168 tensores afectados en F16 (con un incremento de 564 MB) y copio el resto de forma bit-identica. El informe de fusion (merge_report.json) declara un rho medio de 0,9990 y minimo de 0,9911, con 250 de 250 tensores no modificados con SHA-256 identico al original.

## Capacidades

- Generacion de texto en japones e ingles, orientada a dominios financieros y contables.
- Analisis de informes financieros japoneses (有価証券報告書) y expedientes EDINET.
- Razonamiento cuantitativo sobre estados financieros: calculo de valoracion por DCF a cinco anos y de activo neto corriente (NCAV).
- Soporte de tool calling y function calling mediante el conjunto de herramientas deterministas kessan_mcp_tools.py incluido en el repositorio (calculadoras en Python para tablas EDINET en yenes enteros y DCF).
- Razonamiento multi-paso orientado al analisis fundamental de acciones (value investing).
- Capacidades conversacionales multi-turno (etiqueta conversational en Hugging Face).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue como servicio.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) para este ajuste.

## Casos de uso

- Analisis automatizado de informes anuales japoneses: el modelo extrae y resume partidas contables de expedientes EDINET en japones, aprovechando el ajuste especifico sobre este tipo de documento para reducir errores de interpretacion frente al modelo base.
- Valoracion de empresas cotizadas japonesas: combinado con las herramientas MCP incluidas, calcula DCF a cinco anos y NCAV sobre los datos extraidos, delegando la aritmetica exacta en las calculadoras Python para evitar errores de calculo del modelo.
- Investigacion de inversiones (value investing): genera fichas de analisis fundamental con metricas derivadas (per, roe, margen operativo) a partir de los estados financieros, en un flujo de trabajo multi-paso.
- Extraccion estructurada de tablas financieras: convierte tablas EDINET en yenes enteros a formatos estructurados, apoyandose en el tool calling para validar cifras.
- Despliegue local en estaciones de trabajo de analistas: al caber en GPUs de 12-16 GB de VRAM o portatiles con 16 GB de memoria unificada, permite ejecutar el analisis de documentos confidenciales sin enviar datos a la nube.
- Asistente conversacional para equipos de analisis: responde preguntas de seguimiento sobre un mismo informe durante una sesion multi-turno, con contexto configurable (el ejemplo oficial usa 8K tokens).
- Generacion de resumenes bilingues japones-ingles de resultados corporativos para equipos internacionales, gracias al soporte de ambos idiomas.

## Benchmarks y rendimiento

La model card menciona tablas de benchmarks comparativas entre el modelo base y Kessan, y entre Kessan con y sin herramientas deterministas, presentadas como figuras (fig01_base_vs_kessan.png y fig02_mcp_quant_lift.png), pero no se incluyen los valores numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,5-12 GiB de memoria total a 8K de contexto con el archivo Q4_K_M de 9,02 GiB.
- Cabe en GPUs consumer de 12-16 GB de VRAM y en portatiles con 16 GB o mas de memoria unificada.
- Rendimiento declarado: 70-90 tokens por segundo en decodificacion local sobre iGPU de portatil.
- Opciones de despliegue: llama.cpp (version b12847 o superior, con llama-server), Ollama y LM Studio, sin necesidad de flag --lora.
- Parametros de muestreo recomendados por el autor: temperature 0,7, top_p 0,95 y min_p 0,0 (obligatorio para evitar bucles de repeticion segun OpenBMB).
- Para tablas EDINET en yenes enteros y DCF se recomienda adjuntar las herramientas deterministas tools/kessan_mcp_tools.py incluidas en el repositorio.
- No se proporcionan datos de latencia ni throughput para GPUs de datacenter (A100, H100) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kessan-15B-A2.5B-GGUF | 15B totales / 2,5B activos | No disponible (ejemplo a 8K) | ja, en | Apache-2.0 | GGUF Q4_K_M | Ajuste financiero EDINET, fusion F16 del LoRA |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | No disponible | No disponible en la informacion | Apache-2.0 | safetensors y GGUF oficial | Modelo base sin ajuste financiero |
| Kessan-15B-A2.5B (LoRA) | 15B totales / 2,5B activos | No disponible | ja, en | Apache-2.0 | Adaptador LoRA de 16,48 MB | Requiere cargar el adaptador con --lora sobre el modelo base |

No se dispone en la informacion proporcionada de comparaciones con otros modelos financieros de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en finanzas japonesas; su rendimiento fuera del dominio EDINET o del idioma japones puede degradarse respecto al modelo base.
- Solo se declaran los idiomas japones e ingles; no hay soporte documentado de castellano.
- Riesgo de alucinacion en cifras financieras: el propio autor recomienda usar las calculadoras deterministas para aritmetica exacta, lo que implica que el modelo puede cometer errores de calculo por si solo.
- Requiere min_p = 0,0 para evitar bucles de repeticion, segun las indicaciones de OpenBMB; otros valores de muestreo pueden producir degradacion.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye el aviso explicito de que el contenido no constituye asesoramiento financiero ni de inversion.
- El proceso de cuantizacion hibrida preserva el delta del LoRA con un rho minimo de 0,9911, por lo que existe una perdida residual no nula respecto al adaptador en precision completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B-GGUF
- Modelo con adaptador LoRA: https://huggingface.co/Cold-ServeLabs/Kessan-15B-A2.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Cold-ServeLabs/Kessan-EDINET-Quant-SFT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Apoyo al autor (Ko-fi): https://ko-fi.com/coldservelabs
