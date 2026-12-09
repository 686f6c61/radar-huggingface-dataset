# Delower/abduo-inhibin-a-instruction-tuned-conditional-generation

## Resumen

AbDuo Inhibin A — Instruction-Tuned Conditional Generation es un modelo de lenguaje de proteinas especializado en la generacion condicionada de pares de anticuerpos (cadena pesada VH y cadena ligera VL) contra la diana Inhibin A, dentro del programa C-103 (Phase Six). Lo desarrolla el autor de Hugging Face identificado como Delower y parte del checkpoint AbDuo Version B (checkpoint-264936), un modelo fusionado Gemma + Nemotron entrenado exclusivamente con datos de pares VH/VL.

El modelo resuelve un problema muy concreto: dado un bloque de instrucciones que describe atributos medidos deseados (bandas de ipTM, pLDDT, energia de interfaz PyRosetta, ΔG de PRODIGY, area enterrada, contactos de interfaz y score HADDOCK), genera un par VH+VL novel condicionado a esas propiedades. No es un modelo de proposito general: es una herramienta de diseno computacional de anticuerpos con 40.062.464 parametros totales tras la extension del tokenizador.

Es relevante por su enfoque de instruction tuning aplicado a proteinas con atributos fisico-quimicos medidos como condiciones, y por documentar de forma exhaustiva el pipeline de entrenamiento, validacion y evaluacion de generacion. La licencia es "other" y la model card lo declara explicitamente como modelo de investigacion privado, no redistribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion Gemma + Nemotron (modelo de lenguaje de proteinas AbDuo, pares VH/VL) |
| Parametros totales | 40.062.464 (20.139.264 en configuracion base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; alfabeto de aminoacidos de 26 tokens extendido a 57) |
| Licencia | other (modelo de investigacion privado, no redistribuible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AbDuo es un unico modelo fusionado que combina componentes de Gemma y Nemotron, adaptado al dominio de anticuerpos. El preentrenamiento se realizo exclusivamente sobre datos de pares VH/VL (2.691.184 pares), con un 15% de masking y un alfabeto de aminoacidos de 26 tokens. La Version B alcanzo una loss de evaluacion de fusion de 0,34424 (perplejidad 1,4094) y un pLDDT de 94,57 calculado sobre 20 muestras.

El ajuste fino por instrucciones se realizo sobre 289 ejemplos: 189 pares parentales de Inhibin A con atributos medidos en el pipeline (Boltz ipTM y pLDDT, PyRosetta dG de interfaz, PRODIGY ΔG/pKd, area enterrada, contactos de interfaz, HADDOCK) y 100 mutantes noveles de Phase Five generados a partir de esos 189 y procesados por el mismo pipeline. El split es por familia parental (258 train / 31 held-out, 170 familias en train). El tokenizador se extendio de 26 a 57 tokens con 31 tokens de instruccion en 10 grupos de condicion, colocados antes de VH + [SEP] + VL. La receta de entrenamiento fue de 40 epocas solicitadas, batch 16, learning rate 2e-5 cosine, warmup 3 y bf16, con regla de mejor checkpoint basada en epoca de confirmacion (primera epoca con loss media < 0,20 confirmada por 3 epocas consecutivas). El checkpoint final es checkpoint-85 (epoca 5), con loss media de fusion en held-out de 0,21102.

## Capacidades

- Generacion condicionada de pares de anticuerpos VH+VL a partir de un bloque de 31 tokens de instruccion que describen atributos medidos deseados.
- Condicionamiento en 10 grupos: familia parental, tier de calidad, banda de novedad de CDR-H3, banda de pLDDT de complejo, banda de ipTM, banda de dG de interfaz PyRosetta, banda de ΔG PRODIGY, banda de area enterrada, banda de contactos de interfaz y banda de score HADDOCK.
- Generacion condicional e incondicional (el modelo acepta la ausencia de tokens de instruccion, con peor validez).
- Generacion con control de temperatura (evaluado a 0,8, 1,0 y 1,1).
- Novedad de pares y de CDR-H3 respecto al conjunto de entrenamiento (hasta 1,000 en pares y 0,999 en CDR-H3 a temperatura 1,0).
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking: es un modelo de dominio especifico de proteinas.
- No es multilingue en el sentido de lenguaje natural; opera sobre el alfabeto de aminoacidos extendido.

## Casos de uso

- Diseno de candidatos de anticuerpos contra Inhibin A: el modelo genera pares VH+VL condicionados a bandas de ipTM y pLDDT altas (conjunto HIGH), lo que permite producir candidatos con propiedades de union y plegamiento plausibles antes de validacion experimental.
- Priorizacion de leads en programas de descubrimiento: al condicionar por bandas de energia de interfaz (PyRosetta dG, PRODIGY ΔG) y area enterrada, se pueden generar lotes de disenos orientados a interfaces de union estables para su evaluacion downstream.
- Generacion de mutantes noveles con diversidad controlada: la banda de novedad de CDR-H3 permite explorar regiones determinantes de complementariedad sin salir del espacio de familias conocidas, util para campanas de maduracion de afinidad.
- Control de calidad por tier: la condicion de tier de calidad permite generar lotes con perfil de calidad esperado distinto, adecuado para comparar estrategias de seleccion en el pipeline.
- Filtrado previo a plegamiento: como la validez de generacion a temperatura 0,8 es de 0,999, el modelo sirve como generador de alto rendimiento antes de las capas de seleccion y del plegamiento (Layer 7), reduciendo coste computacional en etapas posteriores.
- Investigacion metodologica en instruction tuning para proteinas: el modelo y sus scripts (construccion de dataset, diseno de tokens, preflight, generacion y evaluacion) sirven como referencia reproducible para aplicar condicionamiento por atributos medidos a otros dominios de proteinas.
- Exploracion de la relacion condicion-rendimiento: los brazos de control (HIGH, LOW, UNCONDITIONAL) permiten estudiar cuanto de la validez se debe al condicionamiento frente a la generacion libre.

## Benchmarks y rendimiento

Resultados de generacion del checkpoint de registro (1.000 generaciones por temperatura, condicion HIGH de produccion: ipTM ≥ 0,85, pLDDT ≥ 90, banda HADDOCK alta):

| Temperatura | Validez | Unicidad | Novedad de par vs 289 | Novedad de CDR-H3 vs 289 |
|---|---|---|---|---|
| 0,8 | 0,999 | 1,000 | 1,000 | 0,991 |
| 1,0 | 0,850 | 1,000 | 1,000 | 0,999 |
| 1,1 | 0,736 | 1,000 | 1,000 | 0,999 |

Brazos de control (mismo checkpoint y temperaturas, validez):

| Condicion | T=0,8 | T=1,0 | T=1,1 |
|---|---|---|---|
| HIGH | 0,999 | 0,850 | 0,736 |
| LOW | 0,999 | 0,862 | 0,730 |
| UNCONDITIONAL | 0,988 | 0,732 | 0,500 |

Metricas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Loss de evaluacion de fusion Version B (preentrenamiento) | 0,34424 (perplejidad 1,4094) |
| pLDDT de estructura Version B (20 muestras) | 94,57 |
| Loss media de fusion en held-out (checkpoint-85) | 0,21102 (31 ejemplos) |
| Loss media de fusion por epoca (1-5) | 0,50234 / 0,22018 / 0,18643 / 0,16696 / 0,16801 |
| Preflight | 17/17 checks PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 40,06 millones de parametros, el modelo en bf16 ocupa aproximadamente 80 MB de pesos; la VRAM real dependera del contexto y del batch, pero es holgada en cualquier GPU consumer.
- GPU recomendadas: el run de registro se ejecuto en una T4 de Google Colab (entrenamiento de 48,7 s). Cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; A100/H100 no son necesarios.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos unos pocos GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada); no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles de forma agregada; el entrenamiento de 85 pasos globales (17 pasos/epoca) tardo 48,7 s en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbDuo Inhibin A (este modelo) | 40,06 M | no disponible | Pares VH/VL condicionados a atributos medidos | other (investigacion privada) | Hugging Face, no redistribuible |
| AbDuo Version B (modelo base) | 40,06 M (20,14 M base) | no disponible | Pares VH/VL | no disponible | Hugging Face (Delower/abduo-version-b) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de generacion condicionada de anticuerpos en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion privado: la model card indica explicitamente que no es redistribuible; la licencia "other" impide asumir uso comercial sin autorizacion.
- Dominio muy restringido: solo genera pares VH/VL de Inhibin A dentro del programa C-103; no es un modelo de proposito general ni de lenguaje natural.
- Dataset de ajuste fino muy pequeno (289 ejemplos, 31 en held-out), lo que limita la robustez estadistica de las metricas de evaluacion.
- La validez cae con la temperatura: de 0,999 a 0,8 hasta 0,736 a 1,1 en la condicion HIGH, y hasta 0,500 en generacion incondicional a 1,1.
- Riesgo de alucinacion estructural: las propiedades downstream (plegamiento, Layer 7) se miden, nunca se predicen, antes de cualquier decision de lead; los atributos condicionados no garantizan el comportamiento real de la molecula.
- Sesgo hacia las familias parentales del conjunto de entrenamiento: aunque la novedad de par es 1,000, la novedad de CDR-H3 baja a 0,991 a temperatura 0,8, lo que sugiere reutilizacion de motivos cercanos a los datos originales.
- Ausencia de datos sobre sesgos, idiomas y cuantizaciones; no hay informacion sobre comportamiento fuera del pipeline de evaluacion documentado.
- No hay garantia de que los pesos sean reproducibles fuera del entorno Colab del run de registro, aunque el SHA-256 se verifico entre ese run y la subida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Delower/abduo-inhibin-a-instruction-tuned-conditional-generation
- Modelo base AbDuo Version B: https://huggingface.co/Delower/abduo-version-b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
