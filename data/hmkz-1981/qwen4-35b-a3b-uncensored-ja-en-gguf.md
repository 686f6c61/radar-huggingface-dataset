# hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-JA-EN-GGUF es una cuantizacion en formato GGUF del modelo hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN, una variante "abliterated" (sin alineamiento de rechazo) de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE), orientada a conversacion en japones e ingles y con capacidad de vision. El autor del repositorio es el usuario hmkz-1981, que publica tanto los pesos originales como esta version cuantizada lista para inferencia con llama.cpp.

El modelo declara 56.376.690.560 parametros totales en safetensors, aunque su denominacion comercial es "35B-A3B", lo que sugiere aproximadamente 35.000 millones de parametros activos por token sobre un total mayor, con unos 3.000 millones activos segun el sufijo A3B. La ficha oficial no aporta detalle sobre la composicion exacta del MoE ni sobre el proceso de entrenamiento, por lo que muchos datos tecnicos deben considerarse no disponibles.

Su relevancia practica reside en dos factores: la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y la disponibilidad de pesos GGUF con un fichero mmproj separado que habilita entrada multimodal (vision) en llama.cpp. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la denominacion "A3B"; detalles no disponibles |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | ~3 B (inferido del sufijo "A3B", no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el ejemplo de la model card usa Q4_K_M y un mmproj en F16 |
| Idiomas soportados | Japones e ingles (segun el nombre del modelo y sus tags); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 78,6 GB); el modelo base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE con aproximadamente 56,4 mil millones de parametros totales y una etiqueta que indica unos 3 mil millones activos por token ("A3B"). No se especifica el numero de expertos, la estrategia de enrutamiento, el tipo de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa. La presencia de un fichero mmproj independiente confirma un componente de proyeccion multimodal para vision, integrado en el ecosistema llama.cpp.

El modelo base es una variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante tecnicas de edicion de pesos (abliteration) sobre un modelo Qwen4 original. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales tras la ablacion. Tampoco se detalla el proceso de cuantizacion mas alla del ejemplo de ejecucion con Q4_K_M.

## Capacidades

- Generacion de texto conversacional multi-turno en japones e ingles.
- Razonamiento y respuesta sin filtros de rechazo (variante "uncensored"): el modelo no aplica el alineamiento de seguridad convencional del modelo original.
- Entrada multimodal de vision mediante el fichero mmproj, con soporte en llama.cpp a traves de `llama-server`.
- Posible soporte de tool calling y function calling, no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso no documentadas.
- Multilingue limitado a japones e ingles segun la denominacion; no se confirma soporte de castellano.

## Casos de uso

- Asistencia conversacional en japones: el modelo esta etiquetado explicitamente para japones e ingles, por lo que encaja en productos de atencion al cliente o chatbots para el mercado japones donde se requiera un tono sin restricciones de contenido.
- Analisis de imagenes con descripcion en texto: gracias al fichero mmproj, puede procesar capturas, diagramas o fotos y generar descripciones o respuestas en japones e ingles dentro de llama.cpp.
- Investigacion sobre alineamiento y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo y comparar respuestas frente al modelo original.
- Generacion creativa sin filtros: redaccion de ficcion, guiones o contenido editorial donde el modelo base aplicaria rechazos y el usuario necesita control total sobre el resultado.
- Despliegue local con llama.cpp: el formato GGUF y la cuantizacion Q4_K_M permiten ejecutar el modelo en estaciones de trabajo sin infraestructura de servidor dedicada.
- Prototipado de pipelines multimodales: integracion en herramientas internas que combinen OCR, vision y generacion de texto en un unico endpoint compatible con la API de llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 78,6 GB; una cuantizacion Q4_K_M de un modelo de 56,4 B parametros requiere aproximadamente 32-38 GB de VRAM o memoria unificada, mas el mmproj en F16 (varios GB adicionales).
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU con 2x RTX 4090 (24 GB cada una) para cuantizaciones Q4.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones Q4 o inferiores, aunque con margen ajustado al sumar el mmproj; en GPUs de 16 GB solo con cuantizaciones Q2/Q3 o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` para vision), Ollama si se publica el manifiesto correspondiente; vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-JA-EN-GGUF | 56,4 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, vision via mmproj |
| Qwen2.5-VL-32B | 32 B densos | 128 K (referencia publica) | Apache 2.0 | safetensors, GGUF | Vision oficial, alineado |
| Mixtral 8x7B | 46,7 B totales / 12,9 B activos | 32 K (referencia publica) | Apache 2.0 | safetensors, GGUF | MoE sin vision |
| Qwen2.5-72B | 72 B densos | 128 K (referencia publica) | Apache 2.0 | safetensors, GGUF | Sin vision, alineado |

La comparativa con modelos de referencia se basa en datos publicos de sus fichas oficiales; no se dispone de resultados de benchmarks del modelo evaluado para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de calidad, por lo que no deberia usarse en produccion sin evaluacion propia.
- Repositorio sin traccion (0 descargas, 1 like): no ha sido validado por la comunidad y podria contener errores de cuantizacion o pesos corruptos.
- Variante "uncensored": no aplica filtros de rechazo, lo que implica riesgo de generar contenido danino, ilegal o sesgado; requiere moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion, especialmente en un modelo sin alineamiento y sin datos de evaluacion.
- Idiomas limitados a japones e ingles segun la denominacion; el rendimiento en castellano es desconocido y probablemente deficiente.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el contenido generado.
- El proceso de abliteration puede degradar capacidades de razonamiento y coherencia respecto al modelo Qwen4 original, sin que se documente el impacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN-GGUF
- Modelo base: https://huggingface.co/hmkz-1981/Qwen4-35B-A3B-Uncensored-JA-EN
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
