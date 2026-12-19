# Nanthasit/sakthai-tts-model

## Resumen

SakThai TTS es un modelo de síntesis de voz (text-to-speech) publicado por el autor Nanthasit, derivado del modelo base Kokoro-82M de hexgrad. Se distribuye como exportación en formato GGUF (Q8_0, aproximadamente 141 MB) y está pensado para inferencia en CPU, incluyendo dispositivos de bajos recursos como una Raspberry Pi. Forma parte de la familia SakThai y actúa como la etapa de voz del pipeline del autor.

El modelo cuenta con 81.731.256 parámetros (unos 82 millones) y declara soporte para 15 idiomas: inglés, japonés, coreano, chino, francés, español, portugués, italiano, alemán, polaco, ruso, árabe, hindi, bengalí y tailandés. Su relevancia práctica radica en que ofrece síntesis de voz multilingüe, offline y con licencia MIT en un paquete muy ligero, orientado a escenarios de privacidad, accesibilidad y sistemas sin pantalla.

La información pública disponible es limitada: no se detallan hiperparámetros de arquitectura, composición del dataset de entrenamiento ni proceso de ajuste. El único resultado de benchmark declarado es el MOS de inglés de 3,87, atribuido al paper de Kokoro-82M upstream y marcado como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Kokoro-82M; detalles de arquitectura no publicados en la información proporcionada) |
| Parametros totales | 81.731.256 (aproximadamente 82 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (exportación distribuida, aproximadamente 141 MB) |
| Idiomas soportados | 15: en, ja, ko, zh, fr, es, pt, it, de, pl, ru, ar, hi, bn, th |
| Licencia | MIT |
| Formato de pesos | GGUF (exportación); modelo base en el Hub con 81.731.256 parámetros |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni diseño del decodificador vocacional). El modelo es una derivación de hexgrad/Kokoro-82M, cuantizada y exportada a GGUF, con la librería `kokoro` declarada como `library_name`. El autor referencia tres datasets propios como material de entrenamiento o ajuste: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-kaggle-notebooks`, aunque no se especifica el número de tokens, horas de audio, composición ni si hubo etapas de ajuste supervisado o preferencias.

Como innovación destacable, la model card indica que el modelo puede ejecutarse íntegramente en CPU, con soporte para Raspberry Pi y sistemas sin pantalla, y menciona el uso de espeak-ng como G2P de respaldo para tailandés. También se declara una salida de audio a 24 kHz y voces identificadas como `af_bella` y `af_heart` en los ejemplos de inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 15 idiomas.
- Generación de audio a 24 kHz según los ejemplos de la model card.
- Inferencia local y offline, con soporte explícito para ejecución en CPU.
- Ejecución en dispositivos de recursos limitados, incluida Raspberry Pi.
- Orientación a privacidad: procesamiento local sin dependencia de servicios en la nube.
- Soporte para escenarios de accesibilidad y sistemas sin pantalla.
- Voces múltiples identificadas en los ejemplos (`af_bella`, `af_heart`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni visión, por tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz offline en dispositivos domésticos: el modelo puede sintetizar respuestas en local sin conexión a internet, lo que resulta adecuado para entornos con requisitos de privacidad y para hardware embebido gracias a su tamaño de aproximadamente 141 MB en GGUF.
- Lectura de contenido para accesibilidad: conversión de texto a voz para personas con discapacidad visual o para interfaces sin pantalla, aprovechando el soporte multilingüe y la ejecución en CPU.
- Sistemas de megafonía y avisos en Raspberry Pi: generación de mensajes hablados en tiempo real en dispositivos de bajo coste, dado que el modelo está diseñado para inferencia en CPU.
- Integración en pipelines de agentes como etapa de voz: un modelo de lenguaje genera texto y SakThai TTS lo convierte en audio, formando la etapa de salida del pipeline SakThai del autor.
- Aplicaciones de aprendizaje de idiomas: síntesis de pronunciación en los 15 idiomas soportados para prácticas de escucha y repetición.
- Prototipado rápido de interfaces conversacionales: el demo en Hugging Face Spaces permite probar la síntesis en navegador, lo que facilita validar voces y calidad antes de integrar el modelo en producción.
- Generación de audio para contenidos multilingües: producción de locuciones en varios idiomas con un único modelo y licencia MIT, sin costes de licencia por uso comercial.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| SakThai TTS | Speech Quality (MOS) | Kokoro-82M Paper (upstream English MOS) | MOS (English, upstream Kokoro-82M) | 3,87 | No |

El único resultado declarado en el model-index es el MOS de inglés de 3,87, atribuido al paper de Kokoro-82M upstream y marcado como no verificado. No se han publicado en la información disponible resultados propios del modelo ajustado ni métricas para los demás idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo declara ejecución en CPU y un tamaño de repositorio de 0,1 GB (exportación GGUF Q8_0 de aproximadamente 141 MB), por lo que el requisito de memoria es muy reducido.
- GPU recomendadas: no se especifican; el enfoque declarado es CPU-only.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: librería `kokoro`, exportación GGUF y demo en Hugging Face Spaces; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai TTS | 81.731.256 | No disponible | MOS inglés 3,87 (upstream, no verificado) | MIT | Hugging Face, GGUF, demo en Spaces |
| hexgrad/Kokoro-82M | 82 M (modelo base) | No disponible | MOS inglés 3,87 (referencia upstream) | No disponible en la información proporcionada | Hugging Face |
| Alternativas TTS de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con el modelo base hexgrad/Kokoro-82M, del que SakThai TTS deriva; no se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El único benchmark declarado (MOS 3,87 en inglés) corresponde al modelo upstream Kokoro-82M y está marcado como no verificado; no hay evaluación propia publicada del modelo ajustado.
- No se documentan sesgos conocidos, pero al ser un modelo TTS multilingüe derivado de un base entrenado principalmente en inglés, la calidad en idiomas distintos del inglés puede variar y no está cuantificada.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o entonación anómala en textos fuera de dominio; no hay datos de evaluación al respecto.
- Para tailandés se indica el uso de espeak-ng como G2P de respaldo, lo que puede implicar menor naturalidad que en idiomas con G2P nativo.
- La licencia MIT permite uso comercial, pero el modelo base Kokoro-82M tiene su propia licencia que conviene verificar antes de desplegar en producción.
- No se documentan limitaciones de longitud de contexto ni de entrada de texto.
- La información pública es escasa: no hay detalles de arquitectura, datos de entrenamiento ni métricas por idioma, lo que dificulta una evaluación rigurosa previa a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-tts-model
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-tts
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-kaggle-notebooks: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks
