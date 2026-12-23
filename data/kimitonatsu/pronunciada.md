# kimitonatsu/pronunciada

## Resumen

Pronunciada es un sistema de evaluación de pronunciación y detección de errores de pronunciación en local (on-device) desarrollado por kimitonatsu, distribuido como adaptador sobre el reconocedor fonético ZIPA (`anyspeech/zipa-small-crctc-500k`). Su función es escuchar a un estudiante leer una frase y puntuar cada sonido, cada palabra y la frase completa, comparando la grabación contra el texto esperado. Está pensado para aplicaciones de aprendizaje de idiomas que necesitan evaluación de pronunciación con precisión de nivel de servicio en la nube, pero ejecutándose en el dispositivo del usuario.

El repositorio contiene una copia cuantizada de ZIPA (52 MB en ONNX, pesos en 4 u 8 bits) más unos 26 MB de modelos auxiliares: adaptadores de salida por idioma, calibradores gradient-boosted, modelos de prosodia (tonos del mandarín y acento de palabra), longitud vocálica del japonés, clasificadores de contraste consonántico y variantes nativas aceptadas. Soporta 10 idiomas (inglés, chino, japonés, español, francés, alemán, italiano, portugués, ruso y coreano) y, según el autor, supera significativamente a Azure Pronunciation Assessment y a otros cuatro sistemas en 119 de 163 comparaciones, sin perder significativamente en ninguna.

Su relevancia actual radica en que demuestra que la evaluación de pronunciación de calidad comercial puede ejecutarse en CPU de portátil (el autor afirma 65 veces más rápido que tiempo real) con un modelo de 52 MB, eliminando la dependencia de APIs en la nube y los costes por llamada en aplicaciones de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor fonético ZIPA (CTC) con adaptadores de salida por idioma y calibradores gradient-boosted; modelos auxiliares ONNX de prosodia y longitud |
| Parametros totales | No disponible (copia cuantizada de ZIPA de 52 MB más ~26 MB de modelos auxiliares) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en 4 u 8 bits (`model.q4.onnx`); también disponible `precision="fp32"` con el ZIPA completo |
| Idiomas soportados | en, zh, ja, es, fr, de, it, pt, ru, ko |
| Licencia | other (`apache-2.0-and-cc-by-sa-4.0`) |
| Formato de pesos | ONNX (repo de 0.3 GB) |

## Arquitectura y entrenamiento

Pronunciada no es un modelo único sino un sistema compuesto. La base es ZIPA (`anyspeech/zipa-small-crctc-500k`), un reconocedor de fonemas con salida CTC sobre el que se añaden adaptadores de salida por idioma que corrigen las confusiones sistemáticas de ZIPA en cada lengua. Sobre la evidencia acústica de ZIPA se aplican calibradores gradient-boosted que convierten esa evidencia en probabilidades de aceptación para fonemas, palabras y frases. Además, se incorporan modelos específicos: prosodia para tonos del mandarín y acento de palabra, longitud vocálica para japonés, y clasificadores sobre capas intermedias de ZIPA para contrastes consonánticos (como las consonantes tensas del coreano) que alimentan las puntuaciones de palabra y la comprobación de dos sonidos.

El entrenamiento y la composición exacta del dataset no están detallados en la información disponible. El autor indica que los adaptadores corrigen confusiones sistemáticas por idioma y que los calibradores se entrenan para producir probabilidades de aceptación, pero no se especifican número de tokens, horas de audio ni si hubo ajuste con RLHF/DPO. La innovación técnica destacable es la combinación de un reconocedor fonético cuantizado a 4/8 bits con calibración estadística y modelos auxiliares ligeros, todo en ONNX para inferencia en dispositivo.

## Capacidades

- Evaluación de pronunciación a nivel de sonido, palabra y frase contra un texto de referencia.
- Detección de errores de pronunciación (mispronunciation detection) en 10 idiomas.
- Puntuación de prosodia: tonos del mandarín y acento de palabra.
- Modelado de longitud vocálica en japonés.
- Clasificación de contrastes consonánticos (por ejemplo, consonantes tensas del coreano).
- Comprobación de dos sonidos y variantes nativas aceptadas por idioma.
- Inferencia en dispositivo (on-device) en CPU, sin dependencia de la nube.
- No se mencionan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el pipeline es `audio-classification`.

## Casos de uso

- Aplicaciones de aprendizaje de idiomas: el sistema escucha al estudiante leer una frase y devuelve puntuaciones por fonema, palabra y frase, permitiendo feedback inmediato sin llamadas a la nube y sin coste por petición.
- Evaluación de pronunciación offline en móvil o portátil: al ejecutarse en CPU con un modelo de 52 MB, puede integrarse en apps que funcionan sin conexión o en entornos con privacidad estricta.
- Detección de errores de pronunciación en plataformas educativas: los adaptadores por idioma y los clasificadores de contraste consonántico permiten señalar confusiones concretas (por ejemplo, consonantes tensas en coreano) y alimentar ejercicios correctivos.
- Enseñanza de tonos del mandarín: los modelos de prosodia permiten puntuar los tonos y el acento de palabra, algo que los reconocedores genéricos no cubren.
- Evaluación de longitud vocálica en japonés: el modelo específico de longitud vocálica permite detectar errores de duración de vocales, críticos en japonés.
- Investigación en evaluación automática de pronunciación: al ser open source y reproducible con benchmarks públicos, sirve como línea base para comparar sistemas de evaluación de pronunciación en 10 idiomas.
- Integración en pipelines de corrección automática: la API de Python (`Scorer`) devuelve probabilidades por palabra, lo que permite construir informes detallados o alimentar sistemas de tutoría adaptativa.

## Benchmarks y rendimiento

El autor publica comparaciones frente a Azure Pronunciation Assessment, OpenPronounce, OpenPronounce distilled, Lingolix, TonePerfect y Chivox sobre grabaciones reales de estudiantes evaluadas por expertos y profesores. En 163 comparaciones, Pronunciada es significativamente mejor en 119, igual en 44 y peor en ninguna. La puntuación global comparada por idiomas compartidos:

| Comparado con | Idiomas | Pronunciada | Otro sistema |
|---|---:|---:|---:|
| OpenPronounce | 5 | **0.845** | 0.674 |
| OpenPronounce distilled | 1 | **0.854** | 0.828 |
| Azure | 3 | **0.788** | 0.681 |
| Lingolix | 2 | **0.801** | 0.682 |
| TonePerfect | 3 | **0.788** | 0.693 |
| Chivox | 2 | **0.808** | 0.676 |

Frente a Azure en 84 pruebas públicas con las mismas grabaciones y texto, Pronunciada es significativamente mejor en 52 y Azure en ninguna. En la prueba de sustitución de una palabra por otra a un sonido de distancia, Pronunciada detecta el desajuste más a menudo que Azure en todos los idiomas (de 0.914 frente a 0.909 en ruso hasta 0.995 frente a 0.942 en español). El autor también afirma que el modelo es 65 veces más rápido que tiempo real en CPU de portátil.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo por defecto es una copia ONNX de 52 MB más ~26 MB de modelos auxiliares, apto para CPU.
- GPU recomendadas: no se especifican; el diseño es on-device en CPU. La versión completa de ZIPA (`precision="fp32"`) se descarga del repositorio de anyspeech, pero no se detallan requisitos de GPU.
- Cabe en GPU de consumo: sí, por tamaño (52 MB cuantizado), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: paquete pip `pronunciada` (con `Scorer` en Python y CLI `pronunciada check`), pesos ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline).
- Latencia y throughput: el autor afirma 65 veces más rápido que tiempo real en CPU de portátil; no se dan cifras absolutas de latencia.

## Comparativa con modelos similares

| Sistema | Tipo | Idiomas | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Pronunciada | On-device, ONNX, 52 MB + auxiliares | 10 | apache-2.0-and-cc-by-sa-4.0 | Hugging Face, PyPI, GitHub | Mejor en 119 de 163 comparaciones |
| Azure Pronunciation Assessment | Servicio en la nube | Múltiples | Propietaria | API REST | Inferior en 22 de 29 comparaciones directas |
| OpenPronounce | Open source | 5 en comparación | No disponible | No disponible | Inferior (0.674 frente a 0.845) |
| TonePerfect | Específico de tonos | 3 en comparación | No disponible | No disponible | Inferior (0.693 frente a 0.788) |
| Chivox | Comercial | 2 en comparación | Propietaria | No disponible | Inferior (0.676 frente a 0.808) |
| Lingolix | Comercial | 2 en comparación | Propietaria | No disponible | Inferior (0.682 frente a 0.801) |

## Limitaciones y advertencias

- Los benchmarks son publicados por el propio autor; no se han verificado de forma independiente en la información disponible.
- La licencia es compuesta (`apache-2.0-and-cc-by-sa-4.0`) con enlace a un documento de licencias; hay que revisar las condiciones exactas antes de uso comercial, especialmente por la parte CC-BY-SA 4.0.
- El modelo base ZIPA se distribuye bajo su propia licencia; la copia cuantizada en este repositorio indica en su README qué se cambió, pero conviene verificar compatibilidad de licencias.
- No se detallan sesgos conocidos, tasas de alucinación ni limitaciones de contexto (no aplica contexto de texto).
- La cobertura de idiomas es de 10 lenguas; otros idiomas no están soportados.
- Los resultados frente a Azure se obtuvieron llamando a su API REST (región `westus`) en noviembre de 2026 y sin ajuste sobre esas pruebas; las condiciones pueden variar con el tiempo.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica un proyecto reciente o poco adoptado; la madurez en producción no está contrastada.
- No se especifican requisitos de hardware para la versión fp32 completa de ZIPA.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/pronunciada
- Modelo base ZIPA: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Web oficial: https://pronunciada.dev
- Benchmarks: https://pronunciada.dev/benchmarks/
- GitHub: https://github.com/moglearn/pronunciada
- PyPI: https://pypi.org/project/pronunciada/
- Documento de licencias: https://github.com/moglearn/pronunciada/blob/main/docs/LICENSING.md
- Scoreboard de pruebas frente a Azure: https://github.com/moglearn/pronunciada/blob/main/results/SCOREBOARD.md
