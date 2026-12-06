# Fata-Labs/Atimbang1.0

## Resumen

Atimbang1.0-Tiny es un sistema de decisión ligero publicado por Fata-Labs bajo licencia Apache 2.0. No es un modelo de lenguaje generativo, sino un clasificador de intenciones y enrutador de herramientas: recibe la petición de un usuario y decide a cuál de diez herramientas o acciones debe dirigirse (meteorología, calculadora, búsqueda web, recordatorios, calendario, correo, traducción, resumen, música o ninguna). Está diseñado para operar como capa de decisión previa a un LLM, no como sustituto de este.

Técnicamente es un ensemble de tres modelos clásicos de scikit-learn (dos regresiones logísticas sobre TF-IDF de palabras y caracteres, y un Random Forest sobre características estructuradas) con unos 800K parámetros lineales y un fichero de 11,25 MB. Cubre 30 idiomas naturales y 5 lenguajes de programación, con detección de multi-intención, un módulo Guard de comprobación de confianza y parámetros, y una capa multimodal opcional para imagen y audio.

Su relevancia práctica está en el coste: 15,6 ms de latencia mediana en CPU y un tamaño que permite ejecutarlo en cualquier entorno sin GPU. Sirve para prefiltrar y enrutar peticiones antes de invocar modelos mucho más caros, reduciendo llamadas innecesarias y aportando una vía de escape controlada (`needs_llm`) cuando la confianza es baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de voto suave: TF-IDF de palabras + regresión logística (peso 0,45), TF-IDF de caracteres + regresión logística (peso 0,40), características estructuradas + Random Forest (peso 0,15) |
| Parametros totales | Aproximadamente 800K parámetros lineales más un Random Forest pequeño |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador por cláusulas, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (modelo clásico de scikit-learn, serializado en pickle) |
| Idiomas soportados | 30 idiomas naturales (ar, bn, cs, da, de, el, en, es, fi, fr, he, hi, hu, id, it, ja, ko, ms, nl, no, pl, pt, ro, ru, sv, th, tr, uk, vi, zh) y 5 lenguajes de programación (Go, JavaScript, Python, SQL, TypeScript) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pickle de Python (scikit-learn); fichero de 11,25 MB |

## Arquitectura y entrenamiento

El núcleo (Atimbang Core) es un ensemble de voto suave de tres componentes. El primero vectoriza el texto con TF-IDF de palabras (n-gramas de 1 a 2, 30.000 características) y aplica regresión logística con peso 0,45. El segundo usa TF-IDF de caracteres (n-gramas de 1 a 5, 50.000 características) con regresión logística y peso 0,40. El tercero combina características estructuradas del texto con un Random Forest y peso 0,15. Sobre ese núcleo se añaden dos capas: Guard, que verifica confianza, ambigüedad, parámetros faltantes y disponibilidad de la herramienta, y Router, que genera planes ordenados de herramientas con parámetros y dependencias. La detección de multi-intención se realiza mediante división en cláusulas con refuerzo de indicios verbales.

El entrenamiento se hizo sobre un conjunto equilibrado de 35.000 ejemplos: 100 ejemplos por cada par idioma-etiqueta en 35 idiomas (los 30 naturales más los 5 lenguajes de programación). Tras deduplicación exacta quedaron 34.108 ejemplos únicos, de los que 28.992 se usaron para entrenamiento y 5.116 para test estratificado por idioma y etiqueta. Durante el entrenamiento se dio mayor peso a idiomas y etiquetas débiles. El dataset de entrenamiento no se redistribuye en el repositorio.

## Capacidades

- Clasificación de intención en diez etiquetas: `weather`, `calculator`, `web_search`, `reminder`, `calendar`, `email`, `translation`, `summarization`, `music`, `no_tool`.
- Detección de multi-intención mediante división en cláusulas y refuerzo de indicios verbales (por ejemplo, "busca precios de portátiles y calcula la cuota").
- Enrutamiento de herramientas con planes ordenados, extracción de parámetros y dependencias entre pasos.
- Módulo Guard: pide aclaración cuando faltan parámetros, marca ambigüedad y activa la vía de escape `needs_llm` cuando la confianza es baja o la herramienta no está disponible.
- Capacidades multilingües en 30 idiomas naturales y 5 lenguajes de programación.
- Capa multimodal opcional: entrada de imagen con OCR local (keras-ocr) y entrada de audio con transcripción (faster-whisper).
- No dispone de generación de texto libre, razonamiento generativo ni tool calling en el sentido de los LLM: emite etiquetas de intención y planes de herramientas.

## Casos de uso

- Enrutador previo a un LLM en asistentes conversacionales: se ejecuta en CPU en unos 15,6 ms para decidir si la petición va a cálculo, búsqueda web, calendario o correo, y solo se invoca el modelo generativo cuando el Guard devuelve `needs_llm`.
- Atención al cliente con múltiples herramientas: clasifica la intención del usuario y extrae los parámetros necesarios (fechas, destinatarios, términos de búsqueda) antes de llamar a la API correspondiente, reduciendo llamadas innecesarias.
- Prefiltrado de peticiones en pipelines de agentes: la capa Router genera planes ordenados con dependencias, lo que permite encadenar herramientas de forma determinista antes de recurrir a un agente basado en LLM.
- Aplicaciones de bajo recursos o en el borde: con 11,25 MB y 15,6 ms de latencia en CPU, cabe en entornos sin GPU, dispositivos locales o funciones serverless con requisitos estrictos de coste.
- Procesamiento de documentos con OCR: combinado con keras-ocr, permite clasificar la intención de una petición acompañada de una imagen (por ejemplo, "resume este documento") sin enviar la imagen a un servicio externo.
- Asistentes de voz: con faster-whisper para transcripción, se puede encadenar audio a texto y clasificación de intención en local, útil en escenarios de privacidad o sin conectividad.
- Soporte multilingüe de primer nivel: cubre 30 idiomas naturales, lo que permite desplegar un mismo enrutador en productos con base de usuarios internacional sin modelos por idioma.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en test reservado (5.116 ejemplos) | 95,21% |
| Macro F1 | 95,26% |
| Idiomas más débiles | Húngaro y tailandés, 90,00% |
| Mandarín / japonés | 94,67% / 92,67% |
| Etiqueta más débil | Búsqueda web, 89,04% |
| Cobertura con confianza >= 0,55 | 80,82% |
| Precisión cuando confía | 99,03% |
| Evaluación realista nueva (80 ejemplos) | 88,75% intención, 90,00% acción del Guard |
| JevBench público (231 ítems, lectura zero-shot) | 48,92% |
| Latencia mediana (CPU) | 15,6 ms |
| Tamano del modelo | 11,25 MB |

El resultado de JevBench usa una lectura zero-shot por coseno TF-IDF de los propios codificadores de Atimbang, porque la cabeza entrenada solo cubre sus diez etiquetas de intención. Mide capacidad de decisión general fuera de la tarea del modelo y no es comparable con su precisión in-task.

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse sin GPU; 15,6 ms de latencia mediana por predicción.
- VRAM: no requiere GPU; el fichero de 11,25 MB cabe en memoria principal de cualquier máquina.
- GPU recomendadas: no aplica; no se beneficia de aceleración por GPU para el núcleo de scikit-learn.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla.
- Opciones de despliegue: scripts de Python incluidos (`atimbang_layers.py`, `predict.py`, `atimbang_multimodal.py`) con dependencias de scikit-learn, numpy y pillow. OCR opcional con keras-ocr (unos 40 segundos por imagen en CPU) y transcripción con faster-whisper.
- Throughput: no disponible más allá de la latencia mediana publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atimbang1.0-Tiny | Ensemble clásico de clasificación de intención | ~800K lineales + Random Forest | No disponible | Apache 2.0 | Hugging Face |
| Modelos de clasificación de intención basados en transformers pequeños (por ejemplo, DistilBERT fine-tuned) | Transformer encoder | 66M típicamente | 512 tokens típicamente | Variable según modelo base | Hugging Face |
| Enrutadores basados en LLM (prompting) | LLM generativo | Miles de millones | Miles de tokens | Variable | APIs o pesos abiertos |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada. La comparación relevante es de coste y latencia: Atimbang1.0-Tiny opera en CPU en milisegundos y ocupa 11,25 MB, frente a los cientos de megabytes y la necesidad de GPU de un transformer pequeño o los varios gigabytes de un LLM enrutador.

## Limitaciones y advertencias

- Solo cubre diez etiquetas de intención; las peticiones fuera de alcance pueden forzarse a una etiqueta incorrecta, mitigado pero no eliminado por la vía de escape del Guard.
- La capacidad de decisión general fuera del enrutamiento de intenciones es débil (48,92% en JevBench público) y la calibración de probabilidades en ese dominio es pobre (ECE 0,1485).
- Las decisiones binarias sí/no están a nivel de azar en la lectura zero-shot y no deben usarse como salvaguarda de seguridad.
- El fichero del modelo es un pickle de Python: solo debe cargarse desde fuentes de confianza por riesgo de ejecución de código arbitrario.
- El OCR opcional es lento en CPU (unos 40 segundos por imagen) y requiere un entorno separado.
- El dataset de entrenamiento no se redistribuye, lo que limita la reproducibilidad completa del ajuste.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Fata-Labs/Atimbang1.0
- Paper y documentación: `PAPER.md` y `paper.pdf` en el repositorio de Hugging Face
- Licencia: `LICENSE` en el repositorio de Hugging Face
- Dependencias opcionales: `requirements.txt` en el repositorio de Hugging Face
- keras-ocr (MIT): https://github.com/faustomorales/keras-ocr
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
