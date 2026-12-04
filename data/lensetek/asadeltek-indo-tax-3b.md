# lensetek/asadeltek-indo-tax-3b

## Resumen

Asadeltek Indo Tax & Audit 3B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba, desarrollado por el usuario lensetek. Está especializado en contabilidad, auditoría financiera, fiscalidad indonesia, invocación de herramientas en modo agente y generación de código Python con la librería `Decimal` para garantizar cálculos numéricos exactos. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,93 GB, lo que permite ejecutarlo íntegramente en CPU sin GPU.

El modelo resuelve un problema muy concreto: automatizar tareas contables y fiscales en el contexto normativo de Indonesia, donde los cálculos deben ser deterministas y auditables. Para ello, en lugar de confiar en la aritmética del propio modelo, genera código Python que se ejecuta en un entorno controlado (sandbox), delegando el cálculo a `Decimal`. Es relevante para desarrolladores que construyen asistentes locales para despachos contables o sistemas de cumplimiento fiscal en Indonesia.

Con 3.085.938.688 parámetros y una ventana de contexto operativa de 4096 tokens según el ejemplo de despliegue de la model card, el modelo prioriza la portabilidad y el funcionamiento offline frente a la escala. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue de la model card; el máximo nativo no se especifica) |
| Tipos de cuantizacion | GGUF Q4_K_M (único formato publicado, ~1,93 GB) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repo incluye además pesos safetensors según los metadatos de parámetros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3B parámetros orientado a código. Sobre esa base, el autor aplicó un ajuste fino supervisado para cubrir cuatro dominios: contabilidad, auditoría, fiscalidad indonesia e invocación de herramientas agénticas. La model card describe el resultado como un modelo "unificado" que sustituye a una variante anterior basada en múltiples adaptadores LoRA y una mezcla de expertos (MoE) construida sobre Qwen3-1.7B, disponible en el repositorio `lensetek/asadeltek-indo-tax-moe-5b`.

La innovación principal no es arquitectónica sino de flujo de trabajo: el modelo está entrenado para emitir código Python con `Decimal` en lugar de calcular directamente, de modo que la aritmética fiscal se ejecuta de forma determinista en un sandbox. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El runtime determinista asociado (SQLite3, calculadora fiscal, lectura y escritura de plantillas Excel, OCR y panel de control no HTML) se publica en el repositorio de GitHub `lensetek-int/local-agent-harness`.

## Capacidades

- Generación de texto y razonamiento especializado en contabilidad, auditoría financiera y fiscalidad indonesia.
- Generación de código Python con la librería `Decimal` para cálculos monetarios exactos en rupias.
- Invocación de herramientas (tool calling / function calling) en flujos agénticos de varios pasos.
- Salida estructurada en JSON con esquema estricto (8/8 en la prueba de formato JSON de la model card).
- Ejecución de código en sandbox seguro para validar resultados numéricos (9/12 en la prueba de ejecución Python).
- Capacidades multilingües limitadas a indonesio e inglés.
- Funcionamiento 100 % offline en CPU, sin dependencia de GPU ni de servicios en la nube.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Automatización de la liquidación de impuestos indonesios (PPN, PPh): el modelo genera código Python con `Decimal` que calcula bases imponibles y tipos de forma exacta, y el resultado se ejecuta en el sandbox del harness para producir cifras auditables en rupias.
- Auditoría financiera asistida: a partir de extractos y plantillas Excel, el modelo extrae partidas, propone asientos de ajuste y genera informes estructurados en JSON con trazabilidad de cada cálculo.
- Conciliación contable por lotes: integrado en un pipeline que lee ficheros Excel mediante el runtime del harness, el modelo clasifica movimientos y detecta discrepancias entre libros y extractos bancarios.
- Asistente fiscal para pymes: desplegado con `llama-server` en un VPS sin GPU, responde consultas sobre obligaciones fiscales indonesias y emite el desglose del cálculo en formato JSON verificable.
- Generación de scripts de automatización contable: el modelo produce código Python para tareas repetitivas (amortizaciones, provisiones, cierres mensuales) que el equipo puede revisar y ejecutar en el sandbox.
- Extracción y validación de datos con OCR: combinado con el módulo OCR del harness, procesa facturas escaneadas y valida que los importes extraídos cuadren con los totales declarados.
- Cumplimiento normativo en modo agente: el modelo encadena llamadas a herramientas (consulta a SQLite3, calculadora fiscal, escritura en plantilla Excel) para completar un ciclo de declaración de extremo a extremo.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de una evaluación propia del autor con 8 muestras ocultas y esquema JSON estricto, ejecutada con `llama-server` a `temperature=0.1`. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no deben compararse con resultados de terceros.

| Variante | Aciertos | Precisión | Contabilidad | Auditoría | Fiscalidad ID | Herramientas agénticas |
|---|---|---|---|---|---|---|
| Qwen3-1.7B sin ajuste | 0/8 | 0,0 % | 0/2 | 0/2 | 0/2 | 0/2 |
| Qwen2.5-Coder-3B-Instruct sin ajuste | 0/8 | 0,0 % | 0/2 | 0/2 | 0/2 | 0/2 |
| MoE 5B (4 expertos) | 2/8 | 25,0 % | 0/2 | 2/2 | 0/2 | 0/2 |
| Multi-LoRA 1.7B (4 adaptadores) | 6/8 | 75,0 % | 1/2 | 2/2 | 2/2 | 1/2 |
| Unified 3B (este modelo) | 8/8 | 100,0 % | 2/2 | 2/2 | 2/2 | 2/2 |

Prueba adicional de ejecución de código Python (`Decimal`): 9/12 (75,0 %) de los fragmentos generados se ejecutaron en sandbox y produjeron importes en rupias correctos. No se han publicado resultados en benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo Q4_K_M ocupa ~1,93 GB y cabe en RAM de sistema.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU con al menos 3-4 GB de VRAM puede cargar el modelo mediante `llama.cpp` con offload parcial o total.
- GPU de consumo compatibles: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más, aunque el modelo está pensado para CPU.
- Despliegue: `llama.cpp` (`llama-server`) es el método documentado; también es compatible con Ollama y otros runtimes que acepten GGUF. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles. La model card solo indica que funciona en portátiles convencionales y VPS sin GPU.
- Configuración de referencia: `-c 4096 -t 4` con `llama-server` en `127.0.0.1:8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asadeltek Indo Tax & Audit 3B | 3,08B | 4096 (config. de despliegue) | Fiscalidad y auditoría indonesias, agéntico, Python `Decimal` | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,08B | 32 768 (nativo del modelo base) | Código generalista | Apache 2.0 | Safetensors y GGUF |
| Asadeltek MoE 5B / Multi-LoRA 1.7B | 5B / 1,7B | no disponible | Misma especialización, variante ligera sobre Qwen3-1.7B | Apache 2.0 | GGUF y adaptadores LoRA |

El modelo base sin ajuste obtuvo 0/8 en la evaluación del autor, lo que ilustra la brecha entre un modelo generalista de código y uno especializado en el dominio fiscal indonesio. Frente a la variante Multi-LoRA 1.7B, este modelo unificado ofrece mayor precisión (100 % frente a 75 %) a cambio de un archivo algo mayor (~1,93 GB frente a ~1,3 GB de RAM con adaptadores).

## Limitaciones y advertencias

- La evaluación se basa en solo 8 muestras ocultas y 12 pruebas de ejecución de código; el tamaño muestral es demasiado pequeño para extrapolar el 100 % de precisión a producción.
- Riesgo de alucinación en normativa fiscal: el modelo puede citar tipos impositivos o artículos legales inexistentes o desactualizados; toda salida debe validarse contra la legislación vigente.
- Cobertura lingüística limitada a indonesio e inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Contexto efectivo de 4096 tokens en la configuración documentada, insuficiente para expedientes contables extensos sin troceado previo.
- El cálculo fiable depende del sandbox Python del harness; sin ese runtime, la aritmética del modelo no es determinista.
- Sesgos de dominio: el ajuste fino se centra en el marco fiscal indonesio, por lo que su utilidad fuera de ese contexto es marginal.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; no se documenta un proceso de evaluación independiente.
- El repositorio tiene 0 likes y 806 descargas en el momento de la consulta; es un proyecto de un único autor sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lensetek/asadeltek-indo-tax-3b
- Variante MoE y Multi-LoRA: https://huggingface.co/lensetek/asadeltek-indo-tax-moe-5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Runtime determinista (harness): https://github.com/lensetek-int/local-agent-harness
