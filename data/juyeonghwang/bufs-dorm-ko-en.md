# JuyeongHwang/bufs-dorm-ko-en

## Resumen

`bufs-dorm-ko-en` es un modelo de traduccion coreano-ingles desarrollado por JuyeongHwang (estudiante de la especialidad de chino) en el marco de la asignatura "Creacion de traductores automaticos con IA personalizada" (profesor Ryu Beom-mo) del segundo semestre de 2026 en la Universidad de Estudios Extranjeros de Busan (BUFS). Se trata de un ajuste fino de `Helsinki-NLP/opus-mt-ko-en` especializado en el dominio administrativo del segundo dormitorio de estudiantes internacionales (Oeseong Hall), un nicho muy concreto: mensajes de la oficina administrativa dirigidos a alumnado extranjero.

El modelo parte de la arquitectura MarianMT (transformer seq2seq encoder-decoder) con 77.484.009 parametros y un tamano de repositorio de 0,3 GB. No incorpora ventana de contexto larga ni capacidades generativas generales: es un traductor unidireccional ko→en de dominio restringido, disenado para frases administrativas cortas (entrada truncada a 128 tokens).

Su relevancia practica reside en la mejora medida sobre el modelo base en el corpus de test del propio dominio: BLEU 30,57 frente a 12,55 del baseline y chrF 54,05 frente a 34,03, con una reduccion drastica de errores en terminologia especifica del dormitorio (por ejemplo, "퇴사" pasa de 13 errores a 0). Es un caso de estudio util sobre adaptacion de dominio con corpus pequenos y sobre los limites de las metricas automaticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer seq2seq encoder-decoder) |
| Parametros totales | 77.484.009 (la model card indica 77.943.296) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la model card fija `max_input_length=128` y `max_new_tokens=128` en la evaluacion |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un MarianMT, la arquitectura seq2seq de traduccion neuronal de Helsinki-NLP, con atencion estandar de transformer y sin mecanismos experimentales como atencion lineal o decodificacion especulativa. Se parte de `Helsinki-NLP/opus-mt-ko-en` y se realiza un ajuste fino completo (no LoRA) sobre corpus propio. El autor justifica esta eleccion: con LoRA r=8 sobre `q_proj` y `v_proj` (294.912 parametros entrenables, el 0,38 % del total) el BLEU cae a 20,96 y el chrF a 43,37, frente a 29,51 y 52,18 con ajuste completo sobre el mismo conjunto de 666 pares y 12 epocas. El ajuste completo consumio 2,35 GB de memoria maxima y genero un checkpoint de 310 MB.

El entrenamiento se realizo en dos etapas: primero 12 epocas sobre 2.065 pares (925 pares propios mas 1.400 pares de otros dominios: 900 avisos universitarios y 500 de atencion en oficina de extranjeria), y despues 6 epocas sobre 665 pares propios. La motivacion es empirica: el entrenamiento conjunto en una sola etapa empeoraba el resultado global (BLEU 28,63 frente a 29,51 del entrenamiento solo con datos propios), porque mejoraba areas administrativas comunes pero degradaba las especificas del dormitorio (seguridad y desinfeccion −4,9, correo y paqueteria −3,7). La segunda etapa recupera el vocabulario del dominio. Se uso learning rate 2e-5, batch efectivo 16, semilla 42 y early stopping con paciencia 3. No se menciona RLHF ni DPO. El corpus propio consta de 925 pares divididos en 666 de entrenamiento, 132 de validacion y 127 de test, con 11 categorias tematicas y 3 tipos de frase (aviso 538, consulta 223, respuesta 164), y un glosario de 101 terminos de dominio para unificar la referencia. Los datos con datos personales (nombres, numeros de estudiante, telefonos, numeros de habitacion) se excluyeron en la fase de recogida, y se aplico un control de fuga por similitud (umbral 0,85) sin coincidencias entre train y test.

## Capacidades

- Traduccion unidireccional coreano→ingles de frases administrativas de dormitorio universitario.
- Cobertura de 11 categorias: instalaciones, entrada y salida, convivencia, normativa y avisos, pagos, seguridad y desinfeccion, atencion general, documentacion, correo y paqueteria, tarjetas y control de acceso, y perdidas y robos.
- Manejo correcto de terminologia especifica del dominio (terminos como "퇴사", "입사", "생활관/기숙사", "사생") tras el ajuste fino.
- Traduccion por lotes mediante `batch_decode`, con truncado a 128 tokens de entrada.
- Generacion con busqueda por haces (`num_beams=4`, `do_sample=False`), reproducible y determinista.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada estrictamente al par ko-en; no traduce desde o hacia otros idiomas.
- No incluye postprocesado en el repositorio: la salida es la del modelo puro (el Space de demostracion aplica solo una conversion horaria 24h→12h).

## Casos de uso

- Traduccion asistida de avisos de la oficina del dormitorio: el modelo convierte comunicados coreanos (normativa, horarios, sanciones) en ingles para estudiantes internacionales, con la ventaja de que ha visto el vocabulario especifico del centro y evita traducciones erroneas como "Homeroom" o "Forced Retirement" para "기숙사" y "강제퇴사".
- Atencion en mostrador de la oficina administrativa: traduccion en tiempo real de consultas de residentes (paqueteria, acceso, incidencias) para que el personal pueda responder en ingles sin dominio del idioma; el modelo esta entrenado con frases de tipo consulta (223 ejemplos) y respuesta (164).
- Redaccion bilingue de notificaciones y reglamentos: dado que el corpus incluye el reglamento de sanciones y la guia de instalaciones, el modelo sirve como borrador para publicar normativa en ambos idiomas, siempre con revision humana de fechas, horas e importes.
- Soporte a la gestion de incidencias de seguridad y salubridad: frases sobre plagas, humo o desinfeccion estan cubiertas por la categoria correspondiente, lo que permite generar respuestas en ingles ante reportes de residentes.
- Traduccion de formularios y tramites documentales: la categoria de documentacion y la de pagos permiten traducir instrucciones sobre solicitudes, tasas y plazos, integrables en un formulario web o en un correo automatico.
- Prototipado de asistentes de correo para residencias universitarias: el modelo puede integrarse en un pipeline que reciba el texto coreano de un correo entrante y genere un borrador en ingles para validacion del personal, con bajo coste computacional (2,35 GB de memoria en entrenamiento y un checkpoint de 310 MB).
- Docencia y experimentacion en adaptacion de dominio: por su tamano reducido y su documentacion metodologica detallada (comparativa ajuste completo frente a LoRA, entrenamiento en dos etapas, analisis de errores por categoria), es un caso practico para cursos de NLP aplicado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero). Test de 127 frases, sacrebleu 2.6.0 con `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp`, generacion con `num_beams=4`, `do_sample=False`, `max_new_tokens=128`, `max_input_length=128`.

| Modelo | BLEU | chrF |
|---|---|---|
| Baseline (opus-mt-ko-en sin ajustar) | 12,55 | 34,03 |
| bufs-dorm-ko-en | 30,57 | 54,05 |
| Diferencia | +18,02 | +20,02 |

Errores de terminologia en el conjunto de evaluacion:

| Termino | Apariciones | Errores baseline | Errores modelo |
|---|---|---|---|
| 퇴사 (salida definitiva) | 21 | 13 | 0 |
| 입사 (ingreso) | 13 | 8 | 2 |
| 생활관/기숙사 (residencia) | 36 | 8 | 0 |
| 사생 (residente) | 7 | 5 | 0 |

Comparativa de configuraciones de entrenamiento (mismo test):

| Configuracion | BLEU | chrF |
|---|---|---|
| Solo datos propios (666 pares, 12 epocas) | 29,51 | 52,18 |
| Union simple (2.065 pares, 12 epocas) | 28,63 | 52,40 |
| Dos etapas (2.065 → 665) | 30,57 | 54,05 |

Comparativa ajuste completo frente a LoRA (666 pares, 12 epocas):

| Metodo | Parametros entrenados | Tamano guardado | Memoria maxima | BLEU | chrF |
|---|---|---|---|---|---|
| Ajuste completo | 77.943.296 | 310 MB | 2,35 GB | 29,51 | 52,18 |
| LoRA r=8 (q_proj, v_proj) | 294.912 (0,38 %) | 1,2 MB | 1,41 GB | 20,96 | 43,37 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 310 MB; en fp32 la inferencia requiere aproximadamente 1 GB de VRAM incluyendo activaciones para lotes pequenos, y menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es mas que suficiente. Tambien funciona en CPU para uso por lotes de baja frecuencia.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo documentado por el autor), servidores de inferencia compatibles con modelos seq2seq de Hugging Face, y exportacion a otros formatos no documentada por el autor. El modelo esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (77 M de parametros) y la generacion con 4 haces, se espera una latencia de decenas de milisegundos por frase en GPU consumer, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU en el test del dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bufs-dorm-ko-en | 77,5 M | 128 tokens de entrada (config. de evaluacion) | 30,57 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-en (baseline) | ~77 M | no disponible | 12,55 | Apache 2.0 (heredada) | Hugging Face |
| Otros traductores ko-en de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de proposito general (por ejemplo, modelos multilingues de mayor tamano) no esta documentada en la informacion disponible: no hay resultados de esos modelos sobre el corpus de test del dormitorio, por lo que no es posible establecer una comparacion cuantitativa fiable. La unica comparacion valida es contra el modelo base, medida con el mismo conjunto y la misma configuracion de generacion.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es apto para uso sin revision humana: debe emplearse como borrador y el personal debe verificar nombres propios, fechas, horas, importes y dias de la semana antes de enviar.
- Las metricas automaticas no distinguen el tipo de error: una frase que traduce "17:00" como "7 p.m." obtiene chrF 74,3, por encima de la media de 54,05.
- Persisten errores en la conversion de formato horario de 24 a 12 horas y en la denominacion de dias de la semana (5 de 6 correctos en el test).
- Las categorias con pocos ejemplos (perdidas y robos con 1 frase de test, tarjetas y acceso con 2) tienen metricas inestables.
- El test de 127 frases con una sola referencia hace que diferencias de 1 a 2 puntos puedan ser ruido estadistico.
- El conjunto de test esta publicado; las puntuaciones se midieron antes de su publicacion, y cualquier evaluacion posterior debe comprobar si esas frases se usaron en entrenamiento.
- Fuera del dominio de administracion de dormitorios el modelo no supera al base; no es un traductor ko-en de proposito general.
- No se garantiza el comportamiento con entradas que contengan datos personales (nombres, telefonos, numeros de estudiante), ya que se excluyeron del entrenamiento; se recomienda no introducirlos.
- El repositorio no incluye postprocesado. El postprocesado con glosario de terminos empeoro el chrF (54,05 → 53,71) porque el 34 % de las referencias (304/905) no seguian el glosario; solo la conversion horaria aporto una mejora marginal (54,05 → 54,11). El Space de demostracion aplica solo esa conversion, por lo que sus salidas pueden diferir de las puntuaciones publicadas en el formato de hora.
- Licencia Apache 2.0, heredada del modelo base: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible; al ser un modelo de traduccion de dominio estrecho, el riesgo principal es la traduccion incorrecta de terminos y cifras, no la generacion de contenido inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuyeongHwang/bufs-dorm-ko-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Demo (Space): https://huggingface.co/spaces/JuyeongHwang/dorm-translator
- Datos de entrenamiento, validacion y evaluacion: https://aibootcamp.bufs.ac.kr/archive
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
