# kimitonatsu/pronunciada

## Resumen

Pronunciada es un sistema de evaluacion de pronunciacion y deteccion de errores de pronunciacion que funciona en el dispositivo, desarrollado por kimitonatsu bajo el proyecto moglearn. A diferencia de los servicios en la nube, analiza grabaciones de audio y asigna una puntuacion a cada sonido (fonema), cada palabra y la frase completa, con el objetivo de ofrecer precision comparable a servicios cloud como Azure Pronunciation Assessment sin enviar audio a servidores externos.

El modelo se apoya en ZIPA (`anyspeech/zipa-small-crctc-500k`) como reconocedor de fonemas, en una copia comprimida de 52 MB en formato ONNX con pesos en 4 y 8 bits. Sobre esa base, Pronunciada anade adaptadores por idioma, calibradores de gradient boosting, modelos de prosodia (tonos del mandarin y acento de palabra), longitud vocalica en japones y pequenos clasificadores para contrastes consonantico. El repositorio ocupa 0,7 GB e incluye todos esos componentes auxiliares, de aproximadamente 55 MB en total.

Es relevante porque la evaluacion de pronunciacion de calidad ha estado dominada por APIs propietarias en la nube; Pronunciada propone una alternativa open source, multilingue (35 idiomas declarados, con 10 con modelos propios) y ejecutable en CPU de portatil a 80 veces el tiempo real. En las 163 comparaciones publcadas por el autor frente a cinco sistemas, resulta significativamente mejor en 128, igual en 35 y peor en ninguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador y conjunto de modelos auxiliares sobre ZIPA (reconocedor de fonemas con CTC, variante CRCTC); incluye adaptadores por idioma, calibradores GBDT, modelos de prosodia y redes de puntuacion en ONNX |
| Parametros totales | No disponible (el repo ocupa 0,7 GB; la copia cuantizada de ZIPA pesa 52 MB y los modelos anadidos unos 55 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (operacion a nivel de clip de audio y transcripcion de referencia) |
| Tipos de cuantizacion | Pesos en 4 y 8 bits en copia ONNX (`model.q4-fast.onnx` de 52 MB); variante `fp32` completa disponible en el repo de anyspeech |
| Idiomas soportados | 10 con modelos propios: en, zh, ja, es, fr, de, it, pt, ru, ko; el proyecto declara 35 idiomas en total |
| Licencia | Doble: apache-2.0-and-cc-by-sa-4.0 (enlace a docs/LICENSING.md) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Pronunciada no es un modelo unico sino una cadena de componentes. El nucleo es ZIPA small CRCTC 500k de anyspeech, un reconocedor de fonemas que produce evidencias acusticas a nivel de sonido. Sobre esas evidencias, Pronunciada aplica un adaptador de salida por idioma que corrige las confusiones sistematicas de ZIPA en esa lengua, calibradores de gradient boosting que transforman la evidencia acustica en probabilidades de aceptacion para fonemas, palabras y frases, y una segunda red de puntuacion (`judge/`) cuya salida se promedia con la de los calibradores.

El sistema incorpora modulos especificos segun el idioma: modelos ONNX de tonos del mandarin y de acento de palabra en `prosody/`; modelo de longitud vocalica japonesa en `length/`; clasificadores sobre capas intermedias de ZIPA para contrastes consonantico como las consonantes tensas del coreano, en `coach/`; y variantes nativas aceptadas por idioma en `native/`. La copia cuantizada `model.q4-fast.onnx` almacena pesos en 4 u 8 bits y reescribe operaciones para acelerar la inferencia; se carga por defecto desde la version 1.5.0. No se detallan en la informacion disponible el volumen de datos de entrenamiento, su composicion ni si hubo RLHF o DPO.

## Capacidades

- Evaluacion de pronunciacion a nivel de fonema, palabra y frase a partir de un clip de audio y su transcripcion de referencia.
- Deteccion de errores de pronunciacion y correccion de confusiones sistematicas por idioma mediante adaptadores.
- Puntuacion de prosodia: tonos del mandarin y acento de palabra.
- Modelado de longitud vocalica en japones.
- Clasificacion de contrastes consonantico especificos (por ejemplo, consonantes tensas del coreano) para alimentar la puntuacion de palabras y la comprobacion de dos sonidos.
- Funcionamiento en el dispositivo sin conexion a servicios en la nube, con inferencia en CPU.
- Interfaz de linea de comandos y API de Python (`Scorer`, `scorer.score`).
- Soporte para 10 idiomas con modelos propios y 35 declarados en el proyecto.

## Casos de uso

- Aplicaciones de aprendizaje de idiomas: el `Scorer` recibe un clip del alumno y la frase de referencia, y devuelve probabilidades por palabra y por fonema para mostrar feedback visual inmediato en la app sin depender de una API externa.
- Evaluacion de pronunciacion offline en aulas o dispositivos de bajo coste: al ejecutarse en ONNX a 80 veces el tiempo real en CPU de portatil, permite corregir ejercicios en un portatil o mini-PC sin conexion.
- Deteccion temprana de errores sistematicos en un curso: los adaptadores por idioma y los calibradores identifican confusiones recurrentes (por ejemplo, contrastes consonantico o tonos), utiles para generar informes por alumno.
- Correccion de lectura en voz alta para hablantes no nativos: la puntuacion a nivel de fonema y palabra permite senalar que sonido concreto falla en una frase dada.
- Evaluacion de la prosodia en mandarin: los modelos de `prosody/` puntuan tonos y acento de palabra, un aspecto que la mayoria de los evaluadores genericos no cubre.
- Verificacion de hipotesis en investigacion sobre percepcion y produccion del habla: la salida por fonema y por palabra, junto con las variantes nativas aceptadas, sirve para analizar que realizaciones se consideran aceptables.
- Evaluacion en japones de la longitud vocalica: el modulo `length/` permite distinguir pares minimos por duracion de vocal, util en ejercicios de pronunciacion especificos.
- Integracion en pipelines de evaluacion automatica por lotes: el reparto en paquetes pip y ONNX facilita procesar colecciones de grabaciones sin infraestructura cloud.

## Benchmarks y rendimiento

El autor publica comparaciones frente a Azure Pronunciation Assessment, OpenPronounce, Lingolix, TonePerfect y Chivox sobre grabaciones de alumnos reales. En 163 comparaciones, Pronunciada gana significativamente en 128, empata en 35 y pierde en ninguna. Desglose por sistema (mejor / igual / peor): OpenPronounce 43/15/0, Azure 22/7/0, OpenPronounce destilado 21/6/0, TonePerfect 17/2/0, Chivox 16/2/0, Lingolix 9/3/0.

| Comparado con | Idiomas | Pronunciada | Otro sistema |
|---|---:|---:|---:|
| OpenPronounce | 5 | **0,850** | 0,674 |
| OpenPronounce destilado | 1 | **0,853** | 0,828 |
| Azure | 3 | **0,807** | 0,681 |
| Lingolix | 2 | **0,815** | 0,682 |
| TonePerfect | 3 | **0,807** | 0,693 |
| Chivox | 2 | **0,822** | 0,676 |

Frente a Azure en 84 pruebas publicas con las mismas grabaciones y texto, Pronunciada es significativamente mejor en 66 y Azure en ninguna. En clips de Common Voice votados como correctos o incorrectos por voluntarios, Pronunciada es significativamente superior en ingles, espanol y frances; el caso mas cercano a una perdida es japones (AUC 0,800 frente a 0,835 de Azure, p = 0,054). Desglose por idioma contra Azure (mejor/igual/peor): ingles 16/3/0, mandarin 10/6/0, japones 4/2/0, espanol 6/0/0, frances 5/1/0, aleman 6/1/0, italiano 5/1/0, portugues 4/2/0, ruso 5/1/0, coreano 5/1/0.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje, al no ser un modelo de esa categoria.

## Requisitos de hardware

- Inferencia en CPU de portatil a 80 veces el tiempo real segun el autor, con la copia cuantizada de ZIPA de 52 MB.
- Repositorio de 0,7 GB en disco; el paquete pip incluye los modelos pequenos (unos 55 MB) y la copia cuantizada se descarga en el primer uso.
- La variante `fp32` completa de ZIPA se descarga del repositorio de anyspeech y requiere mas memoria y tiempo que la cuantizada.
- No se especifican VRAM ni GPU recomendadas en la informacion disponible; el diseno apunta a ejecucion en dispositivo (ONNX), no a aceleracion GPU obligatoria.
- Opciones de despliegue: paquete pip `pronunciada`, ejecucion con ONNX Runtime y distribucion en formato ONNX.
- Latencia y throughput: 80 veces el tiempo real en CPU de portatil (dato del autor); no se publican cifras por GPU ni por modelo de CPU.

## Comparativa con modelos similares

| Sistema | Tipo | Idiomas | Licencia | Disposicion | Resultado frente a Pronunciada |
|---|---|---|---|---|---|
| Pronunciada | Open source, en dispositivo | 10 con modelos propios (35 declarados) | apache-2.0-and-cc-by-sa-4.0 | ONNX, pip | referencia (0,807-0,853 en las comparaciones del autor) |
| Azure Pronunciation Assessment | Servicio cloud propietario | No disponible | Propietaria | API | 0,681 en las pruebas comparadas; pierde 22, empata 7 |
| OpenPronounce | Open source | 5 idiomas comparados | No disponible | No disponible | 0,674; pierde 43, empata 15 |
| TonePerfect | No disponible | 3 idiomas comparados | No disponible | No disponible | 0,693; pierde 17, empata 2 |
| Chivox | Propietario | 2 idiomas comparados | Propietaria | API | 0,676; pierde 16, empata 2 |
| Lingolix | No disponible | 2 idiomas comparados | No disponible | No disponible | 0,682; pierde 9, empata 3 |

## Limitaciones y advertencias

- La mayor parte de las pruebas comparativas con grabaciones de alumnos evaluadas por expertos solo esta disponible para unos pocos idiomas; para cubrir los diez idiomas con modelo propio se recurrio a pruebas publicas con Azure.
- En japones la diferencia frente a Azure no es significativa y el resultado es el mas cercano a una perdida (AUC 0,800 frente a 0,835, p = 0,054).
- La licencia es doble y remite a `docs/LICENSING.md`; hay que revisar las condiciones de apache-2.0 y cc-by-sa-4.0 (esta ultima impone atribucion y comparticion bajo la misma licencia a las adaptaciones) antes de uso comercial.
- El modelo depende de ZIPA como reconocedor de fonemas; los errores de transcripcion fonetica de ZIPA se corrigen solo parcialmente mediante adaptadores.
- No hay datos publicados sobre sesgos por acento, dialecto, ruido de fondo ni calidad del microfono.
- Requiere la transcripcion de referencia como entrada; no evalua pronunciacion spontanea sin texto objetivo.
- El proyecto figura con 0 descargas en el momento de la consulta, por lo que el ecosistema de reportes independientes es limitado.
- No se detallan datos de entrenamiento, composicion del dataset ni riesgos de sobreajuste a los conjuntos de evaluacion publicados.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/pronunciada
- Modelo base ZIPA: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Web del proyecto: https://pronunciada.dev
- Benchmarks: https://pronunciada.dev/benchmarks/
- Repositorio GitHub: https://github.com/moglearn/pronunciada
- Documento de licencia: https://github.com/moglearn/pronunciada/blob/main/docs/LICENSING.md
- Paquete PyPI: https://pypi.org/project/pronunciada/
