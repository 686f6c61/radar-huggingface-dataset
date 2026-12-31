# IzumiThe3rd/Suzu-Pleroma-Ennoia

## Resumen

Suzu-Pleroma-Ennoia es un modelo de reordenación (reranking) de candidatos para entrada de texto en chino, desarrollado por IzumiThe3rd como parte de la serie Pleroma del teclado de entrada Suzu. Su función es desambiguar homófonos en pinyin cuando varios candidatos obtienen puntuaciones muy próximas, incorporando memoria de lo escrito previamente para mejorar la precisión de la primera opción.

El modelo no opera de forma autónoma: forma parte de la arquitectura de inferencia Henosis y debe combinarse con Syzygy. Cuando la diferencia entre el primer y el segundo candidato de Syzygy supera 2,5 en log-probabilidad, se adopta directamente el resultado de Syzygy; en caso contrario, Ennoia puntúa los ocho primeros candidatos y se fusionan con pesos 60 % Syzygy y 40 % Ennoia.

Su relevancia radica en que demuestra un caso de uso especializado de IA en el borde (on-device) para IME en chino, con un peso de solo 54,5 MB en formato propietario `.suzuw`, cuantización mixta INT8/FP16 y ejecución completamente local sin persistencia en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (memoria dependiente de la sesión de entrada; el modelo lee el texto ya escrito de forma incremental) |
| Tipos de cuantizacion | INT8 y FP16 en precisión mixta |
| Idiomas soportados | chino (zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.suzuw` (formato propietario de Suzu; no compatible con llama.cpp ni Transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de red, número de capas, dimensión de embeddings ni datos de entrenamiento). Se describe únicamente su papel funcional: un modelo de reordenación a nivel de carácter con vocabulario integrado en el archivo de pesos, que puntúa los ocho mejores candidatos producidos por Syzygy.

La innovación principal es su mecanismo de memoria entre frases: el modelo mantiene en RAM el contexto de lo escrito durante la sesión de entrada, con lectura incremental por segmentos durante los intervalos entre pulsaciones. El coste computacional por pulsación es independiente del número total de caracteres ya introducidos. La memoria se conserva al cambiar de campo de entrada, se limpia tras diez minutos de inactividad o al desactivar la ordenación por IA, y no se lee ni se utiliza en campos de entrada restringidos.

## Capacidades

- Reordenación de candidatos pinyin en chino con memoria de contexto previo.
- Puntuación de los ocho primeros candidatos cuando la diferencia entre el primero y el segundo de Syzygy es inferior a 2,5 en log-probabilidad.
- Fusión ponderada de puntuaciones (60 % Syzygy, 40 % Ennoia).
- Lectura incremental de texto en campos de entrada con contenido extenso durante los intervalos entre pulsaciones.
- Ejecución completamente local con memoria volátil y sin escritura en disco.
- No dispone de generación de texto libre, tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Desambiguación de homófonos en escritura continua: al introducir texto largo en pinyin, Ennoia compara candidatos con puntuaciones cercanas usando el contexto de las frases previas, lo que eleva la tasa de acierto en la primera opción del 94,89 % al 96,82 % en el conjunto de evaluación de 2955 preguntas.
- Corrección de errores en tiempo real en el IME: al integrarse en la arquitectura Henosis de Suzu, el modelo reordena los ocho primeros candidatos sin requerir reescritura manual cuando la confianza de Syzygy es baja.
- Escritura de documentos extensos en macOS: la memoria se mantiene al cambiar de campo y solo se borra tras diez minutos de pausa, lo que permite mantener coherencia terminológica en sesiones de redacción largas.
- Procesamiento privado de texto sensible: al ejecutarse íntegramente en local y no persistir la memoria en disco, resulta adecuado para campos de entrada con contenido confidencial.
- Integración en flujos de entrada con campos restringidos: en campos marcados como restringidos, el modelo no lee el texto ni utiliza memoria previa, lo que permite cumplir requisitos de privacidad en formularios.
- Evaluación de técnicas de reranking ligero en el borde: con 54,5 MB de peso y unos 120 MB adicionales de memoria en M1 Pro, sirve como referencia para experimentos de desambiguación contextual con presupuesto de latencia de milisegundos.

## Benchmarks y rendimiento

Evaluación sobre 2955 preguntas extraídas de palabras repetidas en novelas, con entrada de texto continua en orden original y puntuación realizada por el núcleo de inferencia de Suzu:

| Configuración | Precisión en primera opción |
|---|---:|
| Syzygy (línea base, combinación "refuerzo integral") | 94,89 % |
| Henosis (Syzygy + Ennoia) | 96,82 % |

La mejora es de 1,93 puntos porcentuales, con intervalo de confianza del 95 % de 1,41 a 2,47. De las 2955 preguntas, 61 pasaron de incorrectas a correctas y 4 de correctas a incorrectas. Con la memoria vacía y solo 96 caracteres de contexto por pregunta, la precisión fue del 95,63 %.

En cuatro conjuntos independientes de preguntas cortas sin memoria, tres mejoraron entre 0,76 y 1,56 puntos porcentuales y uno empeoró 0,52 puntos (de 65,36 % a 64,84 %). La model card concluye que el beneficio principal proviene de la entrada continua.

Latencia y memoria en Apple M1 Pro con 8 candidatos y pulsaciones cada 100 ms:

| Métrica | Syzygy | Henosis |
|---|---:|---:|
| Latencia al cambiar de candidato (ms) | ~4 | ~5 |
| Memoria (MB) | ~150 | ~270 |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 120 MB adicionales sobre Syzygy (270 MB totales frente a 150 MB), medidos en Apple M1 Pro.
- GPU recomendadas: no disponible; la model card solo reporta pruebas en Apple M1 Pro.
- Compatibilidad con GPU de consumo: no disponible fuera del ecosistema Apple descrito.
- Despliegue: exclusivamente mediante el núcleo de inferencia de Suzu (versión 3.7.0 o superior); no es compatible con llama.cpp, Transformers, vLLM, TGI ni Ollama.
- Latencia: alrededor de 5 ms por cambio de candidato en la configuración Henosis.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Se trata de un modelo especializado de reranking para IME en chino con formato propietario y acoplamiento a un motor concreto, por lo que no existen alternativas directamente equiparables documentadas en la ficha.

## Limitaciones y advertencias

- Dependencia total de Syzygy: Ennoia no puede utilizarse de forma aislada ni sustituir la ordenación principal.
- Formato propietario `.suzuw`: requiere el núcleo de inferencia de Suzu; no es portable a otros ecosistemas.
- Solo chino: el vocabulario y el entrenamiento están orientados al chino y al pinyin.
- Beneficio condicionado al contexto continuo: en preguntas cortas sin memoria, una de las cuatro evaluaciones empeoró 0,52 puntos porcentuales.
- Memoria volátil: se borra tras diez minutos de inactividad o al desactivar la ordenación por IA, lo que puede reducir la precisión en sesiones intermitentes.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir bajo la misma licencia las obras derivadas.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la tarea de reranking, ya que el modelo no genera texto libre.
- La fecha de creación indicada (2026-12-31) es posterior a la fecha actual; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzumiThe3rd/Suzu-Pleroma-Ennoia
- Repositorio del IME Suzu: https://github.com/1zumiii/suzu-ime
- Modelo Syzygy (serie Pleroma): https://huggingface.co/IzumiThe3rd/Suzu-Pleroma
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
