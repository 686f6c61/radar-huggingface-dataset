# felipedjrg3/fractal-v2

## Resumen

Fractal v2 es un modelo de generación de texto especializado en extracción estructurada de información de documentos mexicanos, desarrollado por el usuario felipedjrg3 y asociado al proyecto `CreAI-mx/fractal`. Su función principal es convertir texto obtenido por OCR de seis tipos de documentos oficiales mexicanos (INE/pasaporte, identificación de representante legal, constancia fiscal, recibo de servicios, escritura de constitución y carta poder) en JSON validado, con un objetivo declarado de procesar documentos en menos de un segundo sobre GPU y sin coste por token.

El modelo parte de Qwen/Qwen3.5-0.8B y se distribuye en formato GGUF cuantizado en Q8_0 (812 MB, build `v1-rc10`). La arquitectura concreta (transformer denso o híbrido), el número de parámetros activos y la longitud de contexto no están detallados en la información disponible; los metadatos del Hub registran 752.393.024 parámetros en los pesos completos.

Su relevancia actual radica en el enfoque: un modelo pequeño, ejecutable en local con `llama-server`, que apunta a un caso de uso muy concreto (document AI en el contexto regulatorio mexicano) con un compromiso explícito de licencia no comercial y de rendimiento medido sobre 61 documentos reales. Es una versión candidata a publicación (release candidate), con evaluación limitada y datos de entrenamiento sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (base: Qwen/Qwen3.5-0.8B; distribuido como GGUF) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (812 MB); no se documentan otras |
| Idiomas soportados | Español (es) |
| Licencia | PolyForm Noncommercial 1.0.0 (uso comercial requiere permiso de CreAI); modelo base Qwen3.5-0.8B bajo Apache 2.0; servidor `llama-server` bajo MIT |
| Formato de pesos | GGUF (safetensors no mencionado) |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna del modelo afinado, más allá de que deriva de Qwen/Qwen3.5-0.8B y que se sirve mediante `llama.cpp`. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que todos los documentos de entrenamiento fueron generados de forma sintética por un generador propio; ninguno era un documento real.

El flujo de inferencia recomendado por el autor no reside únicamente en el modelo: requiere los prompts, la gramática JSON, el enrutado por secciones y la validación del repositorio privado `CreAI-mx/fractal`. Según la propia model card, sin las reglas de validación la precisión cae del 87,4 % al 83,8 %, lo que confirma que parte del rendimiento evaluado depende de ese pipeline externo.

## Capacidades

- Generación de JSON estructurado a partir de texto OCR de documentos mexicanos, con validación asociada en el pipeline del autor.
- Extracción de información de seis tipos documentales: INE/pasaporte, identificación de representante legal, constancia fiscal, recibo de servicios, escritura de constitución y carta poder.
- Procesamiento en español, idioma único declarado en las etiquetas del modelo.
- Integración con endpoints compatibles (`endpoints_compatible`) y modo conversacional (`conversational`).
- Servicio local con `llama-server` de `llama.cpp` (build 13335, Linux x86-64) y flag `--jinja`.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes multi-paso no están documentadas en la información disponible.

## Casos de uso

- Onboarding regulatorio de clientes (KYC): el modelo extrae nombre, CURP, vigencia y domicilio de INEs y pasaportes en formato JSON, lo que permite alimentar sistemas de alta de clientes sin transcripción manual.
- Gestión de expedientes fiscales: conversión automática de constancias fiscales a JSON para su incorporación a bases de datos o ERPs en procesos de facturación y cumplimiento.
- Verificación de poderes y representación legal: extracción de campos de escrituras de constitución y cartas poder para validar facultades de firma en expedientes corporativos.
- Procesamiento de recibos de servicios: estructuración de domicilio, titular, periodo y consumo de recibos domésticos para expedientes de domicilio o validaciones crediticias.
- Automatización documental en volumen: pipelines internos que procesan lotes de OCR y delegan la normalización en el modelo, con validación posterior mediante las reglas del repositorio del autor.
- Prototipos locales sin coste por token: despliegue en portátil o estación de trabajo con GPU para pruebas de conceptos de document AI en el mercado mexicano.
- Integración como servicio HTTP: exposición mediante `llama-server` en el puerto 8080 para consumidores internos compatibles con APIs de endpoints.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 61 documentos reales, tres pasadas, con tiempo mediano en GPU sin OCR:

| Métrica | Fractal v1 | Fractal v2 | LLM medium |
|---|---|---|---|
| Campos correctos | 78,9 % | 87,4 % | 93,0 % |
| Segundos por documento | 0,8 | 0,8 | 20,5 |

Según el autor, los mismos documentos guiaron las reglas de v2, por lo que cabe esperar rendimiento inferior en documentos nuevos. Sin las reglas de validación del pipeline privado, v2 alcanza el 83,8 %. No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- Tamaño del artefacto Q8_0: 812 MB, lo que permite ejecutarlo en una amplia gama de GPU consumer con holgura.
- VRAM estimada: no disponible en la información proporcionada, pero por el tamaño de los pesos Q8_0 debería caber en GPU consumer de gama media; la model card no detalla modelo concreto de GPU utilizado en la medición.
- GPU recomendadas: no se especifica; las métricas de 0,8 s por documento se obtuvieron en "GPU" sin identificar el modelo.
- Opciones de despliegue: `llama-server` de `llama.cpp` (build 13335) con `--jinja`, más el pipeline privado de prompts, gramática JSON y validación del autor. Otros runtimes (vLLM, Ollama, TGI) no están documentados para este artefacto.
- Latencia y throughput: 0,8 segundos por documento en GPU sin OCR (mediana sobre 61 documentos y tres pasadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Especialización | Rendimiento documentado |
|---|---|---|---|---|
| Fractal v2 | 752.393.024 | PolyForm Noncommercial 1.0.0 (base Apache 2.0) | Extracción JSON de documentos mexicanos desde OCR | 87,4 % campos correctos; 0,8 s/doc |
| LLM medium (referencia en el benchmark del autor) | No disponible | No disponible | Extracción documental general | 93,0 % campos correctos; 20,5 s/doc |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B (715M aproximadamente según nomenclatura) | Apache 2.0 | Modelo generalista de generación de texto | No disponible en la información proporcionada |

No se dispone de otros modelos comparables con datos verificables en la información proporcionada. La única referencia comparativa es el "LLM medium" citado por el propio autor, sin identificar ni licencia ni parámetros.

## Limitaciones y advertencias

- Versión release candidate: la model card advierte explícitamente de que es un RC y no un modelo estabilizado.
- Entrada solo de texto OCR: no procesa imágenes; requiere un OCR previo.
- Dominio cerrado: solo cubre seis tipos de documentos mexicanos; fuera de ese conjunto no hay evidencia de funcionamiento.
- Datos de entrenamiento íntegramente sintéticos: ningún documento real formó parte del entrenamiento, lo que añade riesgo de generalización sobre documentos reales.
- Sesgo de evaluación: los documentos de test guiaron las reglas de v2, por lo que se espera un rendimiento inferior en documentos nuevos.
- Dependencia del pipeline privado: sin prompts, gramática JSON, enrutado y validación del repositorio `CreAI-mx/fractal`, la precisión evaluada baja del 87,4 % al 83,8 %, y el score reportado no es reproducible solo con el GGUF.
- Licencia no comercial: el uso comercial está prohibido por PolyForm Noncommercial 1.0.0 y requiere contacto con CreAI; conviene revisar también las obligaciones heredadas de Apache 2.0 del modelo base.
- Contexto e idioma: no se documenta longitud de contexto ni soporte multilingüe; las etiquetas indican solo español.
- Riesgo de alucinación en campos no presentes en el OCR: no se documentan medidas específicas de abstención fuera del pipeline de validación.
- Tamaño efectivo de la evaluación: 61 documentos reales y tres pasadas, muestra pequeña.
- No se documentan mecanismos de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felipedjrg3/fractal-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio privado del pipeline (acceso restringido): `CreAI-mx/fractal`
- Archivos auxiliares en el repo del modelo: `fractal-Q8_0.gguf`, `llama-server-linux-x64.tar.gz`, `SHA256SUMS`, `LICENSE`, `LICENSE-base-model-apache-2.0`
