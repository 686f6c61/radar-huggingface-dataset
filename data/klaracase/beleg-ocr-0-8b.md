# klaracase/beleg-ocr-0.8b

## Resumen

klaracase/beleg-ocr-0.8b es un modelo vision-language de 752 millones de parametros (0,8B) desarrollado por klaracase, derivado de lightonai/LightOnOCR-3-0.8B y ajustado para OCR de documentos contables alemanes e internacionales. Convierte fotos de movil y escaneos de facturas (*Eingangsrechnungen*), tickets (*Kassenbons*), justificantes de gastos (*Bewirtungsbelege* con propinas manuscritas), extractos bancarios (*Kontoauszüge*) y nominas (*Lohnabrechnungen*) en JSON contable valido segun esquema o Markdown limpio.

Su relevancia radica en la combinacion de tamano reducido, licencia Apache-2.0 y ejecucion 100% offline: el paquete GGUF completo ocupa 711 MiB (515 MiB de pesos Q4_K_M mas 196 MiB de proyector de vision) y funciona con unos 1,5 GB de RAM en portatiles, moviles o servidores sin GPU, sin llamadas a la nube. En el split retenido de BelegBench-DE-60 (60 facturas, sin solapamiento) alcanza un 86,7% de JSON listo para contabilizar, frente al 66,7% de PaddleOCR-VL-1.8 y el 68,3% de Mistral OCR.

El modelo esta pensado para el sector contable aleman y europeo, con capacidad de abstencion automatica (`doc_type: "other"`) ante documentos que no son justificantes contables, lo que reduce falsos positivos en pipelines de digitalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (modelo base lightonai/LightOnOCR-3-0.8B); arquitectura interna exacta no disponible |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos) y proyector de vision F16 |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un vision-language derivado de lightonai/LightOnOCR-3-0.8B mediante ajuste fino orientado a documentos contables. La arquitectura interna del backbone (transformer, atencion, capas) no se detalla en la informacion disponible. El despliegue se realiza con dos componentes GGUF: los pesos del modelo cuantizados en Q4_K_M (515 MiB) y un proyector de vision multimodal en F16 (196 MiB), lo que suma 711 MiB en disco.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El ajuste se evalua sobre el dataset BelegBench-DE-60 (keyvan-ai/belegbench, Apache-2.0) y sobre un conjunto sintetico propio de fotos de movil degradadas. El modelo soporta un modo de razonamiento desactivable mediante `enable_thinking` en el chat template (etiquetas think), y el autor recomienda temperatura 0 para extraccion estructurada.

## Capacidades

- OCR de documentos contables alemanes e internacionales: facturas de proveedor, tickets, justificantes de gastos con propinas manuscritas, extractos bancarios con marcadores de debe/haber `S`/`H` y nominas.
- Salida estructurada en JSON valido segun esquema contable (incluye `schema.py` en el repositorio) o en Markdown limpio.
- Abstencion automatica: clasifica documentos no contables como `doc_type: "other"`.
- Vision-language: procesa fotos de movil y escaneos, incluyendo imagenes severamente degradadas.
- Capacidad conversacional y formato image-text-to-text.
- Modo de razonamiento configurable (etiquetas think) desactivable para reducir latencia.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions` via llama-server).
- Multilingue limitado a aleman e ingles.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas de proveedor en gestorias: el modelo convierte fotos de *Eingangsrechnungen* en JSON contable listo para importar en software de contabilidad, con un 86,7% de exito en el split retenido de BelegBench-DE-60.
- Procesamiento de tickets y justificantes de gastos en movilidad: la capacidad de leer propinas manuscritas en *Bewirtungsbelege* y de ejecutarse en un movil o portatil sin GPU permite procesar gastos en el propio dispositivo, sin subir datos sensibles a la nube.
- Conciliacion bancaria: extraccion de extractos (*Kontoauszüge*) respetando los marcadores `S`/`H` de debe y haber para generar asientos contables automatizados.
- Gestion de nominas: extraccion estructurada de *Lohnabrechnungen* para alimentar sistemas de RRHH o auditoria, con la ventaja de que los datos no salen del entorno local.
- Filtrado previo en pipelines documentales: la abstencion automatica (`doc_type: "other"`) permite descartar documentos no contables antes de pasarlos a revision humana, reduciendo carga en el flujo.
- Despliegue en entornos sin GPU: con 711 MiB de GGUF y ~1,5 GB de RAM, es viable en Raspberry Pi, portatiles modestos o servidores CPU-only, con una media de ~11 segundos por pagina en un Ryzen 9 7940HS con grafica integrada y 30-35 segundos en CPU pura.
- Demo en navegador y PWA offline: la demo en demo.klaracase.de/ocr ejecuta el modelo via WebAssembly y OPFS sin subir imagenes, util para pruebas y prototipos.
- Integracion mediante SDK OEM: el autor ofrece un SDK comercial con motor nativo C-ABI/WASM y verificaciones contables para fabricantes que quieran incrustar la extraccion en sus productos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split retenido de BelegBench-DE-60 (60 facturas, `de_02900` a `de_03022`, sin solapamiento) y en un test sintetico propio de fotos de movil degradadas:

| Benchmark | Metrica | beleg-ocr-0.8b | PaddleOCR-VL-1.8 | Mistral OCR | LightOnOCR-3 | Gemini 3.1 Flash Lite |
|---|---|---|---|---|---|---|
| BelegBench-DE-60 | JSON listo para contabilizar | 86,7% (52/60) | 66,7% | 68,3% | no disponible | 96,7% |
| Fotos de movil degradadas (sintetico) | JSON | 61,7% | ~33,4% (1,85x menor) | ~15,0% (4,1x menor) | ~29,4% (2,1x menor) | no disponible |
| Fotos de movil degradadas (sintetico) | Markdown | 55,0% | ~33,3% (1,65x menor) | no disponible | no disponible | no disponible |

Notas: los valores de PaddleOCR-VL-1.8, Mistral OCR y LightOnOCR-3 en el test sintetico se derivan de los factores de mejora indicados por el autor (1,85x, 4,1x, 2,1x, 1,65x) y son aproximados. PaddleOCR-VL-1.8 se evaluo en L4 BF16 y Mistral OCR via OpenRouter API en diciembre de 2026.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,5 GB de RAM en inferencia con Q4_K_M; no requiere GPU.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion CPU-only. El autor menciona pruebas en un AMD Ryzen 9 7940HS con grafica integrada.
- Cabe en consumer GPU y en dispositivos sin GPU: si, en cualquier portatil, movil moderno o Raspberry Pi; el paquete completo son 711 MiB en disco.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), Ollama (via Modelfile con pesos y `mmproj`), LM Studio, SDK de Python con OpenAI client contra llama-server, y navegador via WebAssembly + OPFS (demo PWA).
- Latencia y throughput estimados: ~11 segundos por pagina en Ryzen 9 7940HS con grafica integrada; 30-35 segundos en CPU pura; ~30 segundos a varios minutos por pagina en WebAssembly del navegador segun el dispositivo. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BelegBench-DE-60 JSON | Licencia | Despliegue local |
|---|---|---|---|---|---|
| klaracase/beleg-ocr-0.8b | 0,8B | no disponible | 86,7% | Apache-2.0 | Si, CPU-only (711 MiB GGUF) |
| PaddleOCR-VL-1.8 | no disponible | no disponible | 66,7% | no disponible | Si, con GPU (L4 BF16 en la evaluacion) |
| Mistral OCR | no disponible (API) | no disponible | 68,3% | propietaria | No, solo API en la nube |
| LightOnOCR-3-0.8B | 0,8B | no disponible | no disponible (2,1x peor en test sintetico) | Apache-2.0 (modelo base) | Si |

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste esta orientado al contexto contable aleman y europeo; el rendimiento en documentos de otras jurisdicciones o formatos no contables no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir campos JSON plausibles pero incorrectos en documentos degradados; el autor recomienda verificaciones contables adicionales y el SDK OEM incluye comprobaciones verificadas.
- Limitaciones de contexto e idioma: solo aleman e ingles; la longitud de contexto no esta publicada, lo que dificulta planificar documentos muy largos o multipagina.
- Rendimiento en fotos degradadas: cae al 61,7% en JSON y 55,0% en Markdown sobre fotos de movil severamente degradadas, lejos del 86,7% en escaneos limpios.
- Restricciones de licencia: Apache-2.0 permite uso comercial independiente; el SDK OEM comercial es una oferta separada del autor, no una restriccion de la licencia de los pesos.
- Caveats de produccion: el modo de razonamiento debe desactivarse (`enable_thinking: false` o `--reasoning-budget 0`) y la temperatura fijarse a 0 para extraccion estructurada; Ollama no auto-descarga el proyector `mmproj` y requiere descarga manual; la demo WebAssembly es solo una vista previa en sandbox y no apta para volumen de produccion.
- El modelo es una cuantizacion GGUF Q4_K_M; no se ofrecen pesos en safetensors ni otras cuantizaciones en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klaracase/beleg-ocr-0.8b
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Dataset de evaluacion: https://huggingface.co/datasets/keyvan-ai/belegbench
- Demo en navegador: https://demo.klaracase.de/ocr
- Demo en ingles: https://demo.klaracase.de/en/ocr
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
