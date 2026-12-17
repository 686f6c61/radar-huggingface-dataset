# klaracase/beleg-ocr-0.8b

## Resumen

klaracase/beleg-ocr-0.8b es un modelo de vision-lenguaje (VLM) de 752 millones de parametros, derivado de lightonai/LightOnOCR-3-0.8B y publicado por klaracase, especializado en OCR de documentos contables alemanes e internacionales. Convierte fotos de movil y escaneos en JSON contable valido contra un esquema o en Markdown limpio, y esta disenado para ejecutarse de forma 100 % local en un portatil corriente, un movil moderno o un servidor sin GPU, con un consumo aproximado de 1,5 GB de RAM y sin llamadas a la nube.

Su interes actual radica en que ocupa solo 711 MiB en disco en formato GGUF (515 MiB de pesos Q4_K_M mas 196 MiB de proyector de vision), lo que lo hace viable en entornos sin acelerador. Segun la model card, obtiene un 86,7 % de JSON listo para contabilizar en el benchmark independiente BelegBench-DE-60, frente al 68,3 % de Mistral OCR via API, y un 61,7 % de JSON en fotos de movil muy degradadas. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal), derivada de LightOnOCR-3-0.8B; detalles internos no disponibles |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos) y F16 (proyector de vision `mmproj`) |
| Idiomas soportados | de, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un VLM multimodal de tipo image-text-to-text construido sobre lightonai/LightOnOCR-3-0.8B. La distribucion publicada emplea dos componentes GGUF: los pesos del modelo cuantizados en Q4_K_M (515 MiB) y un proyector de vision en F16 (196 MiB), que se cargan conjuntamente en llama.cpp mediante el parametro `--mmproj`. La model card no detalla la arquitectura interna del encoder visual ni del decoder de lenguaje, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

El ajuste declarado por el autor se orienta a documentos contables alemanes y de la UE: facturas de entrada (Eingangsrechnungen), tickets de caja (Kassenbons) y justificantes de restauracion con propinas manuscritas (Bewirtungsbelege), extractos bancarios (Kontoauszüge) con marcadores de debe/haber S/H, nominas (Lohnabrechnungen) y abstencion automatica (`doc_type: "other"`) ante documentos que no son contables. El modelo se ha evaluado en el benchmark de terceros BelegBench-DE-60.

## Capacidades

- OCR de documentos contables alemanes e internacionales: facturas, tickets, extractos bancarios y nominas.
- Salida estructurada en JSON estricto conforme a un esquema (`schema.py`) con tipos de documento `rechnung`, `kontoauszug`, `kassenbon` y `lohnabrechnung`.
- Salida alternativa en Markdown limpio.
- Manejo de texto manuscrito en campos concretos, como propinas en justificantes de restauracion.
- Interpretacion de marcadores contables S/H en extractos bancarios.
- Abstencion automatica: clasifica como `doc_type: "other"` los documentos que no son objeto de contabilizacion.
- Procesamiento de fotos de movil degradadas y escaneos.
- Idiomas de y en.
- Inferencia 100 % offline sin dependencia de API en la nube.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Contabilidad automatizada de pymes: el modelo procesa facturas de entrada y extrae importes, fechas y datos fiscales en JSON conforme al esquema, listo para volcar en un ERP, sin salida de datos a la nube.
- Gestion de gastos por empleados: los trabajadores fotografian tickets y justificantes de restauracion con el movil; el modelo reconoce propinas manuscritas y genera el registro contable en local.
- Conciliacion bancaria: a partir de extractos en imagen, el modelo interpreta los marcadores S/H y produce un JSON de movimientos utilizable para cuadrar cuentas.
- Digitalizacion de nominas: extraccion de campos de Lohnabrechnungen (brutos, retenciones, neto) en un formato estructurado para archivo o integracion con software de RRHH.
- Despliegue en dispositivo sin GPU: gracias a sus 711 MiB en GGUF y ~1,5 GB de RAM, puede correr en un portatil, un movil o una Raspberry Pi para digitalizar documentos en entornos sin conectividad.
- Filtrado previo de documentos: la abstencion automatica (`doc_type: "other"`) permite descartar envios no contables antes de pasarlos a un pipeline de mayor coste.
- Demo o integracion web local: el autor ofrece una demo en navegador via WebAssembly y OPFS, util para pruebas sin instalacion (con latencias de decenas de segundos a minutos por pagina).

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card, sobre BelegBench-DE-60 (benchmark independiente de terceros, sin plantillas compartidas) y sobre fotos de movil muy degradadas:

| Benchmark | klaracase/beleg-ocr-0.8b | Mistral OCR (via OpenRouter API) | LightOnOCR-3 |
|---|---|---|---|
| BelegBench-DE-60, JSON listo para contabilizar | 86,7 % | 68,3 % | no disponible |
| Fotos de movil degradadas, JSON | 61,7 % | ~15 % (4,1x inferior) | ~29 % (2,1x inferior) |
| Fotos de movil degradadas, Markdown | 55,0 % | no disponible | no disponible |

Los datos de Mistral OCR y LightOnOCR-3 se expresan en la model card como ratios relativos (2,1x y 4,1x); las cifras absolutas de la tabla son derivadas de esos ratios. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,5 GB de RAM en inferencia con Q4_K_M y proyector F16; ejecutable sin GPU.
- GPUs recomendadas: no se especifican; el modelo esta pensado para CPU, aunque puede acelerarse en cualquier GPU compatible con llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con unos 2 GB de VRAM libres (por ejemplo, GTX 1650 o superiores); tambien en portatiles, moviles y Raspberry Pi.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), Ollama (via Modelfile), LM Studio, navegador via WebAssembly/OPFS (demo del autor) y servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Latencia y throughput: no disponibles cifras nativas; en WebAssembly el autor advierte de ~30 segundos a varios minutos por pagina segun el dispositivo, mientras que en llama.cpp nativo o servidor con GPU la latencia baja a menos de un segundo por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klaracase/beleg-ocr-0.8b | ~0,75 B | no disponible | OCR contable DE/EN, JSON estructurado, offline | Apache-2.0 | GGUF en Hugging Face |
| LightOnOCR-3-0.8B (modelo base) | ~0,8 B | no disponible | OCR general | no disponible | Hugging Face |
| Mistral OCR | no disponible | no disponible | OCR via API en la nube | propietaria | API de pago (OpenRouter) |

En BelegBench-DE-60 el modelo supera a Mistral OCR (86,7 % frente a 68,3 % en JSON) y, segun el autor, rinde 2,1 veces mejor que su modelo base LightOnOCR-3 en fotos degradadas. La ventaja diferencial es la combinacion de licencia Apache-2.0, ejecucion offline y salida JSON conforme a esquema contable.

## Limitaciones y advertencias

- El modelo esta especializado en documentos contables alemanes e internacionales; su rendimiento fuera de ese dominio no esta documentado.
- Solo soporta aleman e ingles; otros idiomas no estan garantizados.
- Riesgo de alucinacion en campos extraidos de imagenes de baja calidad; el autor recomienda temperatura 0 y verificacion contable adicional para produccion.
- La model card no detalla sesgos conocidos ni la composicion del dataset de entrenamiento.
- La longitud de contexto no esta publicada, lo que limita planificar documentos muy extensos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte comunitario es minimo.
- La evaluacion de terceros (BelegBench-DE-60) la reporta el propio autor; conviene validar con datos propios antes de un despliegue critico.
- La demo en navegador (WebAssembly) es solo una vista previa y puede tardar minutos por pagina.
- Existe un SDK OEM comercial aparte (`klaracase Beleg OCR SDK`) para integradores; su licencia y condiciones no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klaracase/beleg-ocr-0.8b
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Demo en navegador: https://demo.klaracase.de/ocr (version en ingles: https://demo.klaracase.de/en/ocr)
- Dataset BelegBench-DE-60: https://huggingface.co/datasets/keyvan-ai/belegbench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- Esquema JSON y prompt: archivos `schema.py` y `prompt.txt` en el repositorio del modelo
