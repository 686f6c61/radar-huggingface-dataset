# Dancenteno/voz-nico-piper

## Resumen

Voz Nico es un modelo de síntesis de voz (text-to-speech) en español para el motor Piper, desarrollado por el usuario Dancenteno y publicado bajo licencia Apache 2.0. Se trata de una voz infantil sintética, pensada para sonar como un niño de 8 a 9 años con tono alegre y juguetón, orientada a la lectura de libros infantiles y cuentos. Su aplicación principal es la sección de libros infantiles de la app DriveRead.

El modelo sigue el formato de Piper en su variante `medium`, con una frecuencia de muestreo de 22 050 Hz y una única voz. Se distribuye en formato ONNX con sus ficheros de configuración `.onnx.json` asociados, lo que permite su despliegue con la librería `piper-tts` sin necesidad de infraestructura de GPU dedicada.

Su relevancia radica en ser un ejemplo de voz sintética generada mediante diseño de voz con un modelo generativo (Qwen3-TTS VoiceDesign) y posteriormente destilada a un modelo Piper compacto. Esto permite obtener voces personalizadas con requisitos de cómputo muy reducidos, adecuadas para aplicaciones de lectura asistida en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (variante `medium`), modelo TTS neuronal basado en VITS, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica 0.0 GB de tamano) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de Piper en variante `medium`, un sistema TTS neuronal de la familia VITS que combina un codificador de texto, un estimador de duración y un decodificador acústico de tipo flow para generar audio a 22 050 Hz. No se dispone de datos sobre el número de parámetros ni sobre la arquitectura interna detallada del checkpoint.

El proceso de creación descrito por el autor consta de cuatro pasos: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, licencia Apache 2.0) mediante una descripción textual de un niño de 8 a 9 años alegre y curioso leyendo su cuento favorito; después se generaron clips leyendo frases en español procedentes de Common Voice (CC0); a continuación se filtraron los clips con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. El entrenamiento se prolongó durante 800 épocas. El autor indica explícitamente que es una voz sintética que no imita a ninguna persona real.

## Capacidades

- Síntesis de voz en español a partir de texto plano, con salida en audio WAV a 22 050 Hz.
- Voz infantil única (no multihablante), con tono alegre y juguetón orientado a lecturas de cuentos.
- Ejecución mediante la librería `piper-tts` a partir de línea de comandos o integrada en aplicaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.
- No dispone de control de estilo, emoción ni velocidad más allá de los parámetros estándar del motor Piper.
- Soporte multilingüe limitado al español.

## Casos de uso

- Lectura de libros infantiles en aplicaciones móviles: la voz está diseñada específicamente para narrar cuentos a niños de forma natural, y su formato ONNX compacto permite ejecutarla en dispositivos de consumo sin GPU.
- Audiolibros infantiles de bajo coste: al ser un modelo Piper `medium` de 22 050 Hz, puede generar horas de audio en CPU con latencia baja, adecuado para procesado por lotes de capítulos completos.
- Narración dentro de la app DriveRead: el autor indica que la voz se usa en la sección de libros infantiles de esta aplicación, integrándose como motor TTS local.
- Asistentes de lectura para niños con dificultades lectoras: la voz infantil puede resultar más cercana que voces adultas en herramientas de apoyo a la lectura.
- Generación de contenido educativo y cuentos interactivos: permite crear narraciones personalizadas a partir de texto dinámico en aplicaciones de aprendizaje.
- Prototipado de interfaces conversacionales infantiles: al ser un modelo Apache 2.0 de bajo requisito, sirve para pruebas de concepto de juguetes o asistentes con voz infantil.
- Doblaje o locución sintética de material didáctico: útil para vídeos o presentaciones dirigidas a público infantil donde no se requiera una voz humana real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona únicamente que uno de los ficheros (`es_ES-nico-mejor_mos-medium.onnx`) corresponde al mejor puntaje MOS obtenido durante el entrenamiento, pero no se proporciona el valor numérico de dicha métrica ni comparaciones con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos Piper `medium` en ONNX están diseñados para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; el motor Piper está optimizado para inferencia en CPU.
- Cabe en GPU de consumo: sí, y también en CPU de equipos de escritorio o dispositivos móviles, dado el tamano reducido del checkpoint.
- Opciones de despliegue: `piper-tts` (línea de comandos o API Python), integración en aplicaciones mediante ONNX Runtime; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no son aplicables a modelos TTS.
- Latencia y throughput estimados: no disponible; no se proporcionan cifras en la información facilitada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / variante | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Nico (Dancenteno) | Piper TTS | `medium`, 22 050 Hz | es | Apache 2.0 | Hugging Face |
| Checkpoint base `davefx` de `rhasspy/piper-checkpoints` | Piper TTS | `medium` | es | no disponible en la informacion | Repositorio rhasspy |
| Otras voces Piper en español (p. ej. es_ES) | Piper TTS | `medium`/`low` | es | MIT / Apache 2.0 segun checkpoint | Hugging Face / rhasspy |

La diferencia principal frente a otros checkpoints Piper en español es el diseño de la voz: Nico parte de una voz generada con Qwen3-TTS y afinada para sonar infantil, mientras que los checkpoints estándar de Piper suelen ofrecer voces adultas. No se dispone de datos comparativos de calidad (MOS) entre ellos.

## Limitaciones y advertencias

- Es una voz sintética generada con un modelo generativo; aunque el autor indica que no imita a ninguna persona real, no se documenta una verificación independiente de posibles sesgos o artefactos de la voz de origen.
- Riesgo de alucinación en el sentido de pronunciación incorrecta, entonación extraña o artefactos acústicos en textos fuera del dominio de entrenamiento (frases de Common Voice), especialmente con números, siglas o extranjerismos.
- Limitación de idioma: solo español; no se garantiza un comportamiento correcto con texto en otros idiomas.
- No dispone de control de emoción, velocidad ni estilo más allá de lo que permita el motor Piper.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta las condiciones de los datos de entrenamiento más allá de citar Common Voice (CC0) y el checkpoint `davefx` de `rhasspy/piper-checkpoints`, cuya licencia no se detalla en la información disponible.
- El repositorio indica un tamano de 0.0 GB y 0 descargas, lo que sugiere que el modelo es muy reciente o no ha sido validado por la comunidad; conviene verificar los ficheros antes de usarlo en producción.
- Al ser un modelo de una sola voz, no permite seleccionar hablante ni adaptar el timbre sin reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-nico-piper
- Repositorio Piper (OHF-voice/piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper (rhasspy/piper-checkpoints): https://huggingface.co/rhasspy/piper-checkpoints
- Qwen3-TTS (VoiceDesign): no disponible en la informacion proporcionada
- Common Voice (Mozilla): no disponible en la informacion proporcionada
