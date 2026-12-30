# dimpablo/thhf-phc-v1

## Resumen

THHF-PHC (Qi Bo / 岐伯) es un proyecto publicado por el usuario dimpablo en Hugging Face que, según su model card, no es un modelo de lenguaje autorregresivo al uso, sino un motor de simulación y diagnóstico de medicina tradicional china con verificación formal. El autor indica explícitamente que abandona la arquitectura transformer y la sustituye por geometría determinista (una bola de Poincaré de 16 dimensiones), álgebra tropical Min-Plus para podar rutas clínicamente inviables, dinámica de meridianos de tipo Port-Hamiltonian y 40 teoremas comprobados en Lean 4.

El componente de interfaz es un visor anatómico 3D basado en Z-Anatomy con simulador de acupuntura en tres idiomas (inglés, ruso y chino simplificado). El autor declara que se ejecuta íntegramente en CPU, con menos de 150 MB de RAM y latencia inferior a 150 ms, sin necesidad de PyTorch, CUDA ni llama.cpp.

Su relevancia en el contexto actual es metodológica: propone sustituir la generación probabilística por reglas verificadas formalmente para un dominio de alto riesgo como la medicina, y lo empaqueta en tres contenedores binarios propios (.phb, .cnb, .tcb) de menos de 10 MB en total. Es un proyecto con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con licencia BSL-1.1, por lo que debe tratarse como una propuesta experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: motor determinista con geometria hiperbolica (bola de Poincare de 16 dimensiones), algebra tropical Min-Plus, dinamica de meridianos Port-Hamiltonian y pruebas formales en Lean 4 |
| Parametros totales | No disponible (no es un modelo de parametros en el sentido habitual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos cuantizados; usa contenedores binarios propios .phb, .cnb y .tcb) |
| Idiomas soportados | Ingles, ruso y chino simplificado |
| Licencia | BSL-1.1 (Business Source License 1.1), etiquetada como "other" en Hugging Face |
| Formato de pesos | Binarios propios mmap-ready: .phb, .cnb, .tcb; tamano total del repositorio 0.1 GB (el autor afirma que los contenedores suman menos de 10 MB) |

## Arquitectura y entrenamiento

Segun la model card, el sistema prescinde deliberadamente de capas transformer y se organiza en una "fibration" de cinco capas. La capa semantica multilingue se destila en un contenedor binario, las conexiones se modelan como un connectome disperso de tipo Small-World y las tablas de meridianos se expresan en semiring tropical Min-Plus, donde las rutas inseguras o contradictorias se mapean a infinito para que sean anuladas algebraicamente antes de proponer cualquier protocolo. La geometria hiperbolica (bola de Poincare de 16 dimensiones) se emplea como espacio de representacion.

La seguridad se aborda como propiedad verificada: el autor cita teoremas en Lean 4 como SafeDepthClamping (limitacion de profundidad distal de aguja), AnamnesisFolder (vetos de estado terminal) y BytecodeHardcodeAudit (auditoria de ausencia de valores hardcodeados). No se proporciona informacion sobre volumen de datos de entrenamiento, composicion del dataset, ni sobre uso de RLHF o DPO; tampoco se detalla el proceso de destilacion de los semantica multilingue. El calculo de profundidad fascial incorpora una interfaz BMI-SAT con la restriccion SAT = 0 en dedos y dedos de los pies, y una comprobacion de ray-cast contra una malla osea (bone.glb) para informar la distancia exacta al hueso.

## Capacidades

- Simulacion 3D interactiva de acupuntura con visor anatomico basado en Z-Anatomy y malla osea (bone.glb).
- Localizacion de puntos por codigo WHO o nombre (por ejemplo ST36, LI4, LR3, CV21) o mediante clic directo sobre el cuerpo en 3D.
- Comprobacion de seguridad de insercion: ray-cast de distancia al hueso, calculo de profundidad fascial efectiva con interfaz BMI-SAT y limitacion formal de profundidad con bloqueo de inserciones no seguras.
- Modos de uso Study y Exam: el primero muestra meridianos, organos Zang-Fu y flujos animados de Qi, Sangre, Calor y Humedad; el segundo oculta las pistas y exige localizar el punto por referencias anatomicas y probar la profundidad.
- Soporte de registros de pacientes y de las cuatro examinaciones (Si Zhen, 四诊).
- Interfaz web trilingue (ingles, ruso, chino simplificado) con cambio de idioma en caliente, incluida la nomenclatura de puntos y las citas canonicas (Suwen, Lingshu Jingmai, Yi'an).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso generico, vision, audio ni generacion de texto libre al estilo de un LLM.

## Casos de uso

- Formacion de estudiantes de acupuntura en modo Exam: el alumno inspecciona sintomas, consulta el soporte diagnostico canonico y localiza el punto en el modelo 3D antes de introducir la aguja, con retroalimentacion inmediata sobre la profundidad segura.
- Entrenamiento en seguridad de punción: el motor bloquea inserciones que exceden el limite anatomico mediante el invariante Lean 4 SafeDepthClamping, lo que permite practicar sin riesgo fisico la distancia al hueso y los limites fasciales.
- Practica con variabilidad anatomica segun constitucion: la interfaz BMI-SAT modifica la profundidad fascial efectiva, de modo que el estudiante ve como el tejido adiposo subcutaneo desplaza la profundidad en puntos no distales.
- Apoyo a la consulta clinica como herramienta de referencia: con los registros de pacientes y las cuatro examinaciones, el profesional puede contrastar un protocolo propuesto con las citas canonicas y detectar contraindicaciones antes de aplicarlo.
- Docencia de literatura clasica: las citas de Suwen, Lingshu Jingmai y Yi'an se muestran junto al diagnostico, lo que facilita estudiar la correspondencia entre tratado y punto anatomico.
- Despliegue en entornos con recursos minimos: al ejecutarse en CPU con menos de 150 MB de RAM y latencia inferior a 150 ms, es viable en aulas, portatiles sin GPU o puestos de formacion sin infraestructura dedicada.
- Integracion como motor headless: la rama `cli` del repositorio ofrece un motor de linea de comandos con kernels en C y pruebas Lean 4 sin los activos web 3D, util para insertarlo en pipelines de evaluacion o en herramientas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo declara cifras de rendimiento operativo: 0 GPU, menos de 150 MB de RAM y latencia inferior a 150 ms. No hay medidas de MMLU, HumanEval, GSM8K ni de exactitud diagnostica o de acierto en la localizacion de puntos.

## Requisitos de hardware

- VRAM: 0 GB; el autor afirma explicitamente que el sistema funciona integramente en CPU.
- RAM: menos de 150 MB segun la model card; el repositorio ocupa 0,1 GB en disco y los contenedores binarios (.phb, .cnb, .tcb) suman menos de 10 MB.
- GPU recomendadas: ninguna; no se requiere CUDA. Cualquier CPU de escritorio moderna deberia ser suficiente, aunque no se publican especificaciones minimas de CPU.
- Cabe en GPU de consumo: si, y tambien en equipos sin GPU, siempre que el navegador tenga WebGL habilitado para el visor 3D.
- Software y despliegue: Python 3.10 o superior con biblioteca estandar, NumPy y SQLite; no requiere PyTorch, CUDA ni llama.cpp. La instalacion es `pip install -e .` y el arraque con el comando `qibo`, sirviendo la interfaz en `http://localhost:5174/`. Existe un Makefile con objetivos `make all`, `make build`, `make verify` y `make test` para recompilar kernels C desde `runtime_c/` y verificar las pruebas Lean 4.
- Latencia y throughput: latencia inferior a 150 ms declarada por el autor; no se publica throughput ni datos de concurrencia.

## Comparativa con modelos similares

No disponible. El proyecto no se encuadra en una categoria de modelos comparables: no es un LLM de pesos abiertos con parametros y ventana de contexto medibles, sino un motor deterministico con simulador 3D. No se dispone de alternativas con benchmarks comparables en la informacion proporcionada.

| Criterio | THHF-PHC v1 | Alternativas |
|---|---|---|
| Tipo | Motor deterministico + simulador 3D, sin transformer | No disponible |
| Parametros | No disponible (no aplica) | No disponible |
| Contexto | No disponible | No disponible |
| Licencia | BSL-1.1 | No disponible |
| Benchmarks | No publicados | No disponible |

## Limitaciones y advertencias

- Ausencia total de benchmarks y de evaluacion clinica publicada: las afirmaciones sobre seguridad y precision diagnostica proceden unicamente del autor.
- Riesgo de uso indebido en medicina: pese a la verificacion formal, no hay validacion por pares ni ensayos que respalden el sistema; no debe emplearse como sustituto de juicio clinico profesional.
- Proyecto muy inmaduro en Hugging Face: 0 descargas, 0 likes y fecha de creacion el 22 de diciembre de 2026 con ultima actualizacion el 28 del mismo mes.
- Licencia BSL-1.1: la Business Source License restringe el uso comercial hasta una fecha de cambio que no se detalla en la informacion disponible; debe revisarse el archivo LICENSE antes de cualquier despliegue comercial.
- Idiomas limitados a ingles, ruso y chino simplificado; no hay soporte declarado de castellano.
- La model card aparece truncada en la informacion disponible (se corta en la seccion de De-Qi Probing), por lo que las capas restantes de la arquitectura y detalles de las cuatro examinaciones no se pueden verificar.
- Dependencia de un visor 3D WebGL y de una malla osea (bone.glb) para las funciones de seguridad de profundidad; el comportamiento fuera de la interfaz web (rama `cli`) no se documenta en detalle.
- No es un modelo de lenguaje: no puede usarse para generacion de texto generico, codigo, resumen ni conversacion abierta.
- Incongruencia de etiquetas de idioma: la informacion de Hugging Face lista russo y chino, mientras que la model card incluye tambien ingles.
- Riesgo de sobreinterpretacion del termino "formalmente verificado": los teoremas Lean 4 cubren invariantes concretos (profundidad, vetos de estado, auditoria de hardcode), no la correccion global del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/thhf-phc-v1
- Rama `cli`: https://huggingface.co/dimpablo/thhf-phc-v1/tree/cli
- GitHub: https://github.com/pigeondoves/thhf-phc-v1
- Gitee: https://gitee.com/dimpablo/thhf-phc-v1
- README en ruso: README.ru.md (en el repositorio de Hugging Face)
- README en chino simplificado: README.zh-CN.md (en el repositorio de Hugging Face)
- Capturas de la interfaz: docs/screenshots/en/ (en el repositorio)
