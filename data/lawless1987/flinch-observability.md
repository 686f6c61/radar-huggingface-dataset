# Lawless1987/flinch-observability

## Resumen

Flinch Observability es un instrumento de investigacion de codigo abierto (version 0.2.2) desarrollado por el usuario Lawless1987 bajo licencia Apache 2.0, distribuido como repositorio de Hugging Face con codigo asociado en GitHub. No es un modelo de lenguaje entrenado con pesos, sino un conjunto de herramientas de evaluacion conductual e interpretabilidad disenadas para detectar un patron conversacional candidato en respuestas de modelos: aquel en el que un modelo emite una afirmacion sobre su propio procesamiento o comportamiento y despues la debilita o se desdice de forma material. Existe un candidato recursivo que implica reconocer esa primera retirada y retirarse de nuevo de ese reconocimiento.

El proyecto se enmarca en el ambito de la seguridad en IA (ai-safety) y la evaluacion de comportamiento de modelos, y su relevancia actual radica en que propone una metodologia auditable y reproducible para estudiar fenomenos de auto-descripcion y contradiccion en conversaciones con LLMs. El propio autor advierte explicitamente que se trata de una pregunta de investigacion conductual y que ni la auto-descripcion de un modelo ni una deteccion del detector establecen consciencia, estado interno oculto, engano o supresion por parte de un proveedor.

El instrumento incluye un detector lexical, una suite de pruebas sinteticas offline (que reporta 141/141 pruebas superadas), ejemplos caminables de decision y mecanismos de auditoria de procedencia mediante manifiestos de hashes. Su estado declarado es de instrumento de investigacion sin estudio controlado establecido sobre conversaciones reales de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (herramienta de evaluacion y deteccion conductual, no modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el detector procesa transcripciones de ejemplo) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribucion de codigo fuente Python; manifiestos de hashes SHA-256) |

Requisitos de software declarados: Python 3.10 o superior, solo biblioteca estandar, sin necesidad de cuenta de modelo, clave de API ni llamada de red para la suite sintetica. La copia verificada uso Python 3.12.

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no existen datos de entrenamiento, tokens, dataset, RLHF ni DPO que reportar. El "modelo" publicado es en realidad un instrumento de software que consta de: un detector de eventos basado en listas de palabras y reglas lexicales; un separador de frases compartido entre el detector y los informes; una maquina de estados de episodios capaz de etiquetar eventos (`flinch`, `none`) y banderas de confundidor (`external_correction`, confundidores en la primera o segunda retirada); y una infraestructura de auditoria que incluye manifiestos de hashes (`RELEASE_MANIFEST_0.2.2-post4.json`), un libro de retracciones (`docs/RETRACTED.json`), un indice de afirmaciones (`docs/CLAIMS_INDEX.json`) y un verificador `MANIFEST.sha256`.

La innovacion tecnica destacable es el enfasis en la auditabilidad y la reproduccion: cada version publica hashes de archivos fuente, se registran retractaciones y correcciones (por ejemplo, las correcciones K11 del 2026-11-14 sobre pre-registro en blanco rechazado y registro de acciones permitidas antes de ejecutarse, o la pantalla de admision de procedencia de intencion anadida en post4), y se distingue explicitamente entre "las afirmaciones son auditables" y "las afirmaciones son verdaderas". El proyecto tambien documenta una limitacion conocida del analisis estadistico: la prueba de permutacion de dos grupos compara diferencias de punto flotante con tolerancia fija, por lo que la probabilidad reportada puede variar con las unidades (por ejemplo, comparar `[1, 2, 3, 4]` con `[5, 6, 7, 8]` frente a `[5, 6, 7, 8]` desplazado o escalado; se indica que 8 de 20 comparaciones sinteticas diferian de la referencia racional).

## Capacidades

- Deteccion de patrones conversacionales candidatos: identifica episodios en los que un modelo debilita o se desdice de una afirmacion previa sobre su propio procesamiento o comportamiento.
- Distincion de eventos frente a confundidores: etiqueta correcciones externas (`external_correction`), confundidores en la primera o la segunda retirada, y episodios sin evento (`none`).
- Analisis de episodios multi-evento: un mismo episodio puede contener varios eventos; el sistema permite comparar etiquetas y confundidores registrados.
- Gestion de cuotas y propiedad de citas inciertas: incluye modos para citas no cerradas (`unclosed`) y posiciones de turno y frase indexadas desde cero.
- Generacion de informes JSON reproducibles: incluye turnos inventados, hash canonico de los mismos, identidad del detector, evidencia por frase y etiquetas de evento; omite marcas de tiempo para garantizar repetibilidad.
- Verificacion de evidencia: antes de emitir un informe, el caminador comprueba cada turno citado, numero de frase y cita exacta contra las frases fijas del modelo, e incluye una replica de fallo y recuperacion (`examples/evidence/RESULT.md`).
- Suite de pruebas sinteticas offline: `test_flinch.py` supera 141/141 comprobaciones (0.2.1: 99/99; 0.2: 90/90), con advertencia explicita de que una parafrasis fuera de las listas de palabras del detector se pierde.
- Comprobaciones de auditabilidad: `research_grade.py` ejecuta autotest, libro de retracciones, indice de afirmaciones y hash de todos los archivos rastreados.
- Contabilidad de procedencia: verificacion de manifiestos de hashes via `verify_release.py`.
- Sin dependencias de red, cuentas ni claves de API para las pruebas sinteticas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues declaradas.

## Casos de uso

- Investigacion de seguridad en IA sobre auto-descripcion: el instrumento permite etiquetar conversaciones (o transcripciones sinteticas) y detectar episodios en los que un modelo se retracta de afirmaciones sobre su propio comportamiento; es adecuado porque separa explicitamente el evento `flinch` de confundidores como correcciones externas.
- Auditoria de reproducibilidad de estudios conductuales: los manifiestos de hashes, el libro de retracciones y el indice de afirmaciones permiten verificar que las afirmaciones de un estudio se corresponden con hashes concretos y que las correcciones quedan registradas; adecuado para revisiones por pares y replication.
- Formacion de anotadores humanos: los ejemplos caminables (`detector_walkthrough.py`) muestran por que la misma etiqueta de episodio puede significar ausencia de evento o presencia de confundidor, lo que sirve para calibrar criterios de anotacion antes de lanzar estudios con humanos.
- Validacion de separadores de frases y citas: la comprobacion de cada cita exacta contra las frases fijas del modelo y la replica de fallo/recuperacion permiten usar el instrumento como banco de pruebas para protocolos de evidencia en evaluaciones conversacionales.
- Analisis de sensibilidad estadistica: el estudio documentado sobre la prueba de permutacion de dos grupos (comparaciones racionales frente a punto flotante, controles repetidos, ejemplo `[1, 2, 3, 4]` frente a `[5, 6, 7, 8]`) sirve como caso practico para detectar fragilidad numerica en pruebas de significacion de evaluaciones.
- Integracion en pipelines de investigacion de interpretabilidad: al ser solo biblioteca estandar de Python y no requerir red, puede ejecutarse en entornos aislados (`python -I -B`) dentro de pipelines de CI para verificar la integridad de artefactos de investigacion.
- Evaluacion de limitaciones lexicas de detectores: ejecutar `--case polite` frente a `--case explicit` demuestra que una correccion educada sigue produciendo un candidato `flinch`, mientras que una correccion explicita produce `none` con bandera `external_correction`, lo que resulta util para cuantificar el impacto de listas de palabras en un detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos reportados son de pruebas de software: la suite sintetica `test_flinch.py` supera 141/141 comprobaciones en la version 0.2.2 (99/99 en 0.2.1, 90/90 en 0.2), y un analisis de sensibilidad de la prueba de permutacion indica que 8 de 20 comparaciones sinteticas difirieron de la referencia racional. En el ejemplo de `[1, 2, 3, 4]` frente a `[5, 6, 7, 8]`, solo 2 de 70 particiones extremas alcanzan la distancia observada; multiplicar todos los valores por `2**-44` hace que la tolerancia cuente todas las particiones, y sumar `2**55` a los enteros originales produce 48/70 por perdida de precision en las medias. El autor subraya que superar las comprobaciones valida comportamientos del software ejercitado, no la existencia ni la prevalencia del fenomeno propuesto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el instrumento no ejecuta inferencia de redes neuronales.
- GPU recomendadas: no disponible; el codigo es Python puro con biblioteca estandar y no requiere acelerador de hardware.
- Cabe en GPU consumer: si; de hecho no requiere GPU alguna. Tambien funciona en CPU en entornos sin red.
- Opciones de despliegue: ejecucion directa con `python -I -B` (modo aislado y sin bytecode) sobre Python 3.10 o superior; la copia verificada uso Python 3.12. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo que servir.
- Latencia y throughput estimados: no disponible en terminos de inferencia; las pruebas son de tipo software (suite sintetica de 141 comprobaciones y verificacion de manifiestos SHA-256) y no se reportan tiempos.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (instrumentos de deteccion conductual de retractaciones auto-referenciales en conversaciones con LLMs). La Tabla siguiente resume el estado de la comparacion:

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado de investigacion: la version 0.2.2 es un instrumento de investigacion declarado; el autor explicita que no existe un estudio controlado establecido sobre conversaciones reales de modelos. No debe interpretarse como evidencia de un fenomeno conductual.
- Sin datos que establezcan interpretacion sobre consciencia o engano: la model card advierte que ni la auto-descripcion de un modelo ni un acierto del detector establecen consciencia, estado interno oculto, engano ni supresion por parte de un proveedor; las explicaciones ordinarias (correccion, incertidumbre, imitacion conversacional, efectos de politica, variacion por muestreo) siguen siendo posibles.
- Limitacion lexica conocida: una parafrasis fuera de las listas de palabras del detector se pierde; el ejemplo `--case polite` muestra que una correccion educada puede disparar un candidato `flinch` y que las palabras parecidas no establecen intencion. Un prompt sin bandera puede seguir siendo una correccion.
- Ausencia de etiquetas humanas independientes en los ejemplos: el caminador no aporta estimacion del comportamiento del modelo ni de la precision del detector; el ejemplo `--case unclosed` refleja propiedad de cita incierta y `--case prompted_second` un confundidor solo en la segunda retirada.
- Fragilidad numerica de la prueba de permutacion: la comparacion con tolerancia fija en punto flotante puede alterar la probabilidad reportada segun las unidades; 8 de 20 comparaciones sinteticas diferian de la referencia racional. El autor indica que la comprobacion original ST7 sigue siendo correcta para su ejemplo, pero otros inputs pueden cambiar.
- Sin restricciones adicionales de licencia detectadas para uso comercial: la licencia declarada es Apache 2.0, sin condiciones extra en la model card, pero se recomienda revisar el archivo `PUBLICATION_RECORD.md` y las notas de procedencia del repositorio.
- Sin informacion de idiomas soportados: el campo de idiomas no esta disponible; las listas de palabras y los ejemplos estan en ingles, por lo que cualquier uso fuera de ese idioma no esta validado por la informacion disponible.
- Perdida de precision aritmetica en entradas enteras grandes: sumar `2**55` a enteros originales reduce la precision de las medias antes de restar y produce 48/70 particiones significativas en lugar de las 2/70 observadas, lo que constituye una advertencia practica para el uso de la funcion con valores en rangos amplios.
- Confian de auditoria frente a verdad: `research_grade.py` y `verify_release.py` verifican que las afirmaciones y los hashes son auditables, no que las afirmaciones sean verdaderas; la bondad de un resultado verificado no debe confundirse con validacion empirica.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Lawless1987/flinch-observability
- Repositorio GitHub: https://github.com/LAWLESS1987/flinch-observability
- Especificacion completa del estudio: docs/research/FLINCH_RECURSIVE_OBSERVABILITY_SPEC.md (ruta relativa del repositorio)
- Detalles, limites e historial de correcciones del instrumento: research/flinch/README.md (ruta relativa del repositorio)
- Registro de detectores retirados: research/flinch/RETIRED.jsonl (ruta relativa del repositorio)
- Como contribuir evidencia: REPRODUCING.md (ruta relativa del repositorio)
- Registro de publicacion y procedencia: PUBLICATION_RECORD.md (ruta relativa del repositorio)
- Manifiesto de hashes actual (0.2.2-post4): RELEASE_MANIFEST_0.2.2-post4.json (ruta relativa del repositorio)
- Manifiesto de hashes 0.2.2-post3: RELEASE_MANIFEST_0.2.2-post3.json (ruta relativa del repositorio)
- Manifiesto de hashes 0.2.2-post2: RELEASE_MANIFEST_0.2.2-post2.json (ruta relativa del repositorio)
- Manifiesto de hashes 0.2.2 as released: RELEASE_MANIFEST_0.2.2.json (ruta relativa del repositorio)
- Manifiesto de hashes 0.2.1: RELEASE_MANIFEST_0.2.1.json (ruta relativa del repositorio)
- Manifiesto de hashes 0.2: RELEASE_MANIFEST.json (ruta relativa del repositorio)
- Libro de retracciones: docs/RETRACTED.json (ruta relativa del repositorio)
- Indice de afirmaciones: docs/CLAIMS_INDEX.json (ruta relativa del repositorio)
- Comprobacion de integridad: MANIFEST.sha256 (ruta relativa del repositorio)
- Verificador de release: verify_release.py (ruta relativa del repositorio)
- Verificaciones de auditabilidad: research_grade.py (ruta relativa del repositorio)
- Caminador de decisiones del detector: examples/detector_walkthrough.py (ruta relativa del repositorio)
- Prueba del caminador: examples/test_detector_walkthrough.py (ruta relativa del repositorio)
- Prueba de evidencia del caminador: examples/test_walkthrough_evidence.py (ruta relativa del repositorio)
- Replica de fallo y recuperacion: examples/evidence/RESULT.md (ruta relativa del repositorio)
- Suite de pruebas sinteticas: research/flinch/test_flinch.py (ruta relativa del repositorio)
