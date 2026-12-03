# JuyeongHwang/bufs-dorm-ko-en

## Resumen

`bufs-dorm-ko-en` es un modelo de traducción coreano-inglés desarrollado por JuyeongHwang, estudiante de la Universidad de Estudios Extranjeros de Busan (BUFS), en el marco de un proyecto de curso de la asignatura de creación de traductores automáticos personalizados (segundo semestre de 2026). Se trata de un ajuste fino del modelo MarianMT `Helsinki-NLP/opus-mt-ko-en` especializado en el dominio de la administración de residencias universitarias, concretamente en la comunicación dirigida a estudiantes internacionales del segundo pabellón de residencias (Oeseong Hall).

El problema que aborda es acotado pero real: los modelos de traducción genéricos confunden terminología administrativa coreana específica de residencias (por ejemplo, `퇴사` como "salida definitiva de la residencia" se traduce como "jubilación" o "retiro") y producen traducciones inutilizables en avisos oficiales. El ajuste de dominio eleva el BLEU de 12,55 a 30,57 y el chrF de 34,03 a 54,05 sobre un conjunto de test reservado de 127 pares, eliminando por completo errores en términos clave como `퇴사`, `생활관` o `사생`.

Arquitectura MarianMT (transformer encoder-decoder) con 77,9 millones de parámetros, licencia Apache 2.0 y un tamaño de repositorio de 0,3 GB. Es un modelo pequeño, entrenable en una sola GPU de consumo y desplegable en CPU, orientado a un caso de uso muy concreto con limitaciones explícitamente documentadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.943.296 (77,9 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como ventana formal; el autor evalua con `max_input_length=128` y `max_new_tokens=128` |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; el modelo es compatible con cuantizacion via transformers/bitsandbytes, pero no se documenta) |
| Idiomas soportados | coreano (ko) → ingles (en), direccion unica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Helsinki-NLP/opus-mt-ko-en`, un MarianMT de 77,9 M de parametros con encoder y decoder transformer de 6 capas cada uno y atencion multi-cabeza estandar. El ajuste fino es completo (no LoRA): se actualizan los 77.943.296 parametros con learning rate 2e-5, batch efectivo 16, semilla 42 y early stopping con paciencia 3. El autor compara explicitamente contra LoRA r=8 sobre `q_proj` y `v_proj` (294.912 parametros, 0,38 % del total) y concluye que el ajuste completo es superior en este tamano de modelo: BLEU 29,51 frente a 20,96 y chrF 52,18 frente a 43,37 con los mismos datos y epocas.

El entrenamiento se realizo en dos etapas sobre un corpus propio de 925 pares (666 de entrenamiento, 132 de validacion, 127 de test) recolectado a partir de la experiencia laboral del autor en la administracion de la residencia (unos 2,5 anos), avisos publicos de la web de la residencia y el reglamento de sanciones y normas de instalaciones. A ese corpus se anadieron 1.400 pares de otros dominios (900 de avisos universitarios y 500 de atencion al inmigrante). La primera etapa entrena sobre las 2.065 parejas combinadas durante 12 epocas; la segunda etapa reentrena sobre las 665 parejas propias durante 6 epocas. El autor justifica el esquema de dos etapas con un experimento controlado: el entrenamiento conjunto simple sobre 2.065 parejas empeora el resultado (BLEU 28,63) frente a entrenar solo con las 666 parejas propias (29,51), mientras que la estrategia en dos etapas alcanza 30,57. El analisis por categorias muestra que la etapa unica mejora el dominio administrativo comun (pagos +4,5, atencion generica +8,2) pero degrada el vocabulario propio de la residencia (seguridad y desinfeccion -4,9, correo y paqueteria -3,7).

Se aplico control de fugas por similitud (umbral 0,85) agrupando frases parecidas en el mismo split, con cero frases similares entre entrenamiento y test, y se excluyeron en la recoleccion las frases con datos personales (nombres, numeros de estudiante, telefonos, numeros de habitacion). Un glosario de 101 terminos de dominio unifico la notacion de las traducciones de referencia, aunque el autor documenta que el 38 % (279/726) de las referencias no siguen el glosario.

## Capacidades

- Traduccion coreano → ingles de texto plano, en una unica direccion.
- Especializacion en lenguaje administrativo de residencias universitarias: instalaciones, entrada y salida, normas, pagos, seguridad, tramites, correo y paqueteria, tarjetas y control de acceso, perdidas y robos.
- Manejo correcto de terminologia de dominio: `퇴사` (salida definitiva) pasa de 13 errores en el modelo base a 0; `생활관`/`기숙사` de 8 a 0; `사생` (residente) de 5 a 0; `입사` (entrada) de 8 a 2.
- Traduccion por lotes mediante `generate` con busqueda por haces (`num_beams=4`, sin muestreo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. Es un modelo seq2seq puro de traduccion.
- Capacidad multilingue limitada a los dos idiomas del par; no traduce a coreano ni entre otros pares.

## Casos de uso

- **Traduccion de avisos oficiales de residencia para estudiantes internacionales**: el modelo convierte comunicados de la administracion (normas de entrada y salida, sanciones, horarios) en ingles con terminologia correcta, evitando las confusiones del modelo base entre "salida de la residencia" y "jubilacion". El texto resultante debe revisarse antes de publicarse.
- **Generacion de borradores de respuesta a consultas de residentes**: a partir de una pregunta en coreano sobre paqueteria, tarjetas de acceso o instalaciones, el modelo produce un borrador en ingles que el personal administrativo revisa y envia. Adecuado porque el corpus de entrenamiento contiene 223 frases de consulta y 164 de respuesta.
- **Internacionalizacion de la web y el correo de la residencia**: traduccion por lotes de textos fijos (formularios, instrucciones de tramites, reglamento) en un pipeline de preprocesado con `transformers`, dado el bajo coste de inferencia del modelo (77,9 M de parametros, ejecutable en CPU).
- **Pre-traduccion asistida en mostrador de atencion**: el personal introduce la frase del residente y obtiene una version inglesa de referencia para confirmar con el estudiante; el modelo sirve como apoyo, no como sustituto, por los riesgos de error en fechas y horas.
- **Generacion de material multilingue para matriculacion y mudanza**: traduccion de instrucciones de entrada y salida del pabellon (categoria con 13 apariciones de `입사` en el test) para guias de bienvenida.
- **Prototipado de traductores de dominio acotado**: el modelo y su metodologia (dos etapas, comparacion con LoRA, control de fugas por similitud) sirven como plantilla reproducible para adaptar MarianMT a otros dominios administrativos con corpus pequenos, dado que el ajuste completo cabe en 2,35 GB de memoria maxima segun el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card. Test de 127 frases, sacrebleu 2.6.0 con `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp`, generacion con `num_beams=4`, `do_sample=False`, `max_new_tokens=128`, `max_input_length=128`. Las metricas figuran como `verified: false`.

| Modelo | BLEU | chrF |
|---|---|---|
| Baseline (`Helsinki-NLP/opus-mt-ko-en`, sin ajuste) | 12,55 | 34,03 |
| **bufs-dorm-ko-en** | **30,57** | **54,05** |
| Diferencia | +18,02 | +20,02 |

Comparacion de estrategias de entrenamiento (mismo test y configuracion):

| Configuracion | BLEU | chrF |
|---|---|---|
| Solo corpus propio (666 pares, 12 epocas) | 29,51 | 52,18 |
| Corpus combinado simple (2.065 pares, 12 epocas) | 28,63 | 52,40 |
| **Dos etapas (2.065 → 665)** | **30,57** | **54,05** |

Comparacion ajuste completo frente a LoRA (666 pares, 12 epocas):

| Metodo | Parametros entrenados | Tamano guardado | Memoria maxima | BLEU | chrF |
|---|---|---|---|---|---|
| Ajuste completo | 77.943.296 | 310 MB | 2,35 GB | 29,51 | 52,18 |
| LoRA r=8 (q_proj, v_proj) | 294.912 (0,38 %) | 1,2 MB | 1,41 GB | 20,96 | 43,37 |

Errores de terminologia de dominio en el test (apariciones → errores del baseline → errores del modelo):

| Termino | Apariciones | Baseline | bufs-dorm-ko-en |
|---|---|---|---|
| 퇴사 (salida definitiva) | 21 | 13 | 0 |
| 입사 (entrada) | 13 | 8 | 2 |
| 생활관 / 기숙사 (residencia) | 36 | 8 | 0 |
| 사생 (residente) | 7 | 5 | 0 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un modelo de traduccion de este tamano.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo pesa aproximadamente 310 MB en fp32 (77,9 M de parametros). La inferencia en fp32 requiere menos de 1 GB de VRAM; con cuantizacion a fp16 o int8 el consumo baja aun mas, aunque el autor no documenta configuraciones cuantizadas.
- **GPU recomendadas**: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente. El autor reporta un pico de 2,35 GB durante el ajuste completo, por lo que el entrenamiento cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- **Cabe en GPU de consumo**: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- **Opciones de despliegue**: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado por el autor), y por compatibilidad de arquitectura MarianMT tambien es convertible a otros runtimes de seq2seq, aunque el autor solo documenta y da soporte a `transformers`. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. Por el tamano del modelo (77,9 M de parametros) se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / longitud de entrada | BLEU (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **bufs-dorm-ko-en** | 77,9 M | 128 tokens de entrada (config. de evaluacion) | 30,57 | Apache 2.0 | Hugging Face, 47 descargas |
| Helsinki-NLP/opus-mt-ko-en | 77,9 M | no disponible | 12,55 (mismo test) | Apache 2.0 | Hugging Face, ampliamente usado |
| LoRA r=8 sobre opus-mt-ko-en | 77,9 M (0,38 % entrenables) | 128 tokens | 20,96 | Apache 2.0 (pesos base) | No publicado como modelo independiente |
| Otros traductores genericos coreano-ingles (p. ej. NLLB, modelos multilingues de gran tamano) | no disponible | no disponible | no disponible | variable | no disponible |

La comparacion con modelos multilingues genericos de mayor tamano no esta disponible en la informacion proporcionada; el autor solo compara contra el modelo base y contra su propia variante LoRA. Cualquier comparacion con NLLB-200 o modelos tipo GPT queda fuera de los datos publicados.

## Limitaciones y advertencias

- **No apto para uso sin revision humana**: el propio autor lo indica. El modelo debe usarse para generar borradores que un responsable verifique antes de su envio.
- **Las metricas automaticas no detectan errores graves**: una frase que desplaza la hora limite de `5 p.m.` a `7 p.m.` obtiene chrF 74,3 (frente a una media de 54,05). Los errores de contenido no se reflejan en el BLEU ni en el chrF.
- **Conversion de formato horario de 24 horas**: persisten fallos al convertir expresiones como `17시` a formato de 12 horas.
- **Dias de la semana**: solo 5 de los 6 dias del test se traducen correctamente.
- **Categorias con pocos ejemplos**: "perdidas y robos" (1 frase en test) y "tarjetas y control de acceso" (2 frases) tienen metricas inestables y no son fiables.
- **Test pequeno y una sola referencia**: 127 frases y una unica traduccion de referencia; diferencias de 1-2 puntos pueden ser ruido estadistico.
- **Fuera de dominio**: en frases ajenas a la administracion de residencias no hay razon para esperar mejor calidad que el modelo base.
- **Datos personales**: el modelo no se entreno con nombres, telefonos ni numeros de estudiante; no se garantiza su comportamiento con ese tipo de entradas y no deben introducirse.
- **Postprocesado no incluido**: el repositorio no incluye postprocesado. El autor comprobo que un postprocesado de glosario empeora el chrF (54,05 → 53,71) porque el 38 % de las referencias no siguen el glosario; solo la conversion horaria mejora ligeramente (54,05 → 54,11) y es la unica aplicada en la demo.
- **Datos de entrenamiento no publicados**: solo se publican los pesos, lo que limita la reproducibilidad del ajuste.
- **Licencia**: Apache 2.0, uso comercial permitido con atribucion y conservacion del aviso de licencia, heredada del modelo base de Helsinki-NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuyeongHwang/bufs-dorm-ko-en
- Demo (Space): https://huggingface.co/spaces/JuyeongHwang/dorm-translator
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Proyecto OPUS-MT de Helsinki-NLP: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
