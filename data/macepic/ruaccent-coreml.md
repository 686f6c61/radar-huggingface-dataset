# MacEpic/ruaccent-coreml

## Resumen

RUAccent para Core ML es una conversión al formato Core ML de los modelos y diccionarios del proyecto RUAccent, desarrollado originalmente por Denis Petrov (Den4ikAI). Su función es resolver un problema muy concreto del procesamiento del ruso: la colocación de marcas de acentuación (tildes) sobre el texto y la desambiguación entre las letras е y ё, que en ruso escrito suelen aparecer sin diacrítico y cambian la pronunciación de la palabra.

El paquete incluye tres modelos especializados: uno para homógrafos (palabras que se escriben igual pero se acentúan de forma distinta), otro para la distinción е/ё y un tercero para asignar acentuación a palabras que no están en el diccionario. Cada modelo se acompaña de su vocabulario correspondiente, y se complementa con un diccionario compacto de acentos (`accents.dict`) y diccionarios JSON de homógrafos y ё.

La relevancia de esta conversión radica en que traslada el pipeline de RUAccent al ecosistema de Apple mediante Core ML, lo que permite ejecutar la acentuación en dispositivos Apple sin depender de ONNX Runtime. Es un artefacto de nicho orientado a aplicaciones de síntesis de voz, aprendizaje de ruso o herramientas de lectura asistida en plataformas Apple. El repositorio es de tamaño reducido y tiene un uso muy limitado (75 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos convertidos de ONNX a Core ML; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato Core ML, sin detalle de precision) |
| Idiomas soportados | ruso (ru); incluye un diccionario auxiliar de pronunciación en inglés derivado de CMUdict |
| Licencia | MIT (los pesos originales, MIT/Apache 2.0; `cmudict.dict` bajo BSD-2-Clause) |
| Formato de pesos | `.mlpackage` (Core ML), diccionarios `.dict` y `.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los tres modelos (`homograph.mlpackage`, `yo.mlpackage`, `accent.mlpackage`). Lo que sí se indica es que MacEpic convirtió los modelos ONNX originales de RUAccent y de `ruaccent/accentuator` (revisión `b78ae5ea`) al formato Core ML, y reempaquetó los diccionarios asociados. Por tanto, el entrenamiento y el diseño de los modelos corresponden al proyecto upstream de Den4ikAI, no a esta conversión.

El funcionamiento del pipeline se apoya en una combinación de modelos neuronales y diccionarios: el diccionario `accents.dict` contiene acentuaciones ordenadas y compactas, los ficheros JSON almacenan los diccionarios de homógrafos y de ё, y los tres modelos cubren los casos que los diccionarios no resuelven. `cmudict.dict` es un diccionario auxiliar de pronunciación inglesa derivado de CMUdict (revisión `74790861`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Colocación de marcas de acentuación (tildes) sobre texto en ruso.
- Desambiguación de homógrafos: distingue palabras escritas igual con acentuación distinta.
- Resolución de la ambigüedad е/ё en texto ruso.
- Acentuación de palabras fuera de diccionario mediante el modelo `accent`.
- Consulta de pronunciación inglesa a través de `cmudict.dict` (auxiliar, no es el objetivo principal).
- Ejecución nativa en el ecosistema Apple mediante Core ML.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión.

## Casos de uso

- Síntesis de voz en ruso (TTS): antes de pasar el texto a un motor de voz, el modelo inserta las tildes para que el sintetizador pronuncie correctamente palabras ambiguas como homógrafos; es el caso de uso central del proyecto.
- Aplicaciones de aprendizaje de ruso: mostrar la acentuación correcta sobre el texto ayuda a estudiantes a memorizar la posición del acento, usando `accents.dict` y el modelo `accent` para palabras desconocidas.
- Herramientas de lectura asistida en macOS/iOS: integrar los `.mlpackage` en una app nativa permite resaltar tildes y resolver е/ё en tiempo de ejecución sin servicios externos.
- Corrección de diccionarios y corpus: el pipeline puede enriquecer léxicos con marcas de acento y variantes ё, útil en proyectos de lingüística computacional.
- Preprocesado para motores de reconocimiento de voz o alineamiento fonético: la acentuación y la desambiguación е/ё mejoran la calidad de las transcripciones fonéticas.
- Normalización de texto para motores de búsqueda o indexación en ruso: distinguir homógrafos y ё reduce falsos positivos en coincidencias léxicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser modelos Core ML pensados para inferencia en Apple Silicon o dispositivos Apple, el consumo se gestiona a través de los frameworks del sistema.
- GPU recomendadas: no aplica en el sentido de GPU de servidor; el destino son chips Apple (M-series, A-series) con soporte Core ML.
- Cabe en GPU consumer: sí, en el ecosistema Apple; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML (Xcode, Core ML Tools), integración en apps macOS/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MacEpic/ruaccent-coreml | Acentuación y е/ё con Core ML | Ruso | Core ML | MIT | Hugging Face |
| ruaccent/accentuator (upstream) | Acentuación y е/ё | Ruso | ONNX (según la model card) | MIT/Apache 2.0 | Hugging Face |
| RUAccent (Den4ikAI, GitHub) | Acentuación y е/ё | Ruso | Repositorio de código | MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la diferencia principal es el formato de despliegue (Core ML frente a ONNX) y el empaquetado de diccionarios.

## Limitaciones y advertencias

- Ámbito muy restringido: solo resuelve acentuación y е/ё en ruso; no es un modelo de lenguaje general.
- Dependencia del upstream: la calidad y el comportamiento dependen de los modelos de RUAccent y `ruaccent/accentuator`; esta conversión no aporta mejoras de precisión documentadas.
- Sin benchmarks: no hay métricas publicadas de exactitud en esta conversión, por lo que la evaluación en producción debe hacerse por cuenta propia.
- Plataforma limitada: el formato Core ML restringe el despliegue a dispositivos y frameworks Apple; no es portable a entornos Linux o Windows sin conversión adicional.
- Licencias: el código es MIT, pero `cmudict.dict` está bajo BSD-2-Clause de Carnegie Mellon University y requiere atribución; conviene revisar los términos del upstream antes de uso comercial.
- Sin datos de sesgos ni de alucinación: no se documentan evaluaciones de sesgo; al no ser un modelo generativo, el riesgo de alucinación se limita a errores de acentuación o desambiguación.
- Repositorio de baja adopción (75 descargas, 0 likes): menor probabilidad de mantenimiento y soporte comunitario.

## Enlaces

- [Hugging Face: MacEpic/ruaccent-coreml](https://huggingface.co/MacEpic/ruaccent-coreml)
- [GitHub: RUAccent (Den4ikAI)](https://github.com/Den4ikAI/ruaccent)
- [Hugging Face: ruaccent/accentuator](https://huggingface.co/ruaccent/accentuator)
- [GitHub: CMUdict](https://github.com/cmusphinx/cmudict)
