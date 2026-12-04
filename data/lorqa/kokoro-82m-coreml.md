# Lorqa/kokoro-82m-coreml

## Resumen

Kokoro-82M Core ML es una conversión al formato Core ML del modelo de síntesis de voz Kokoro-82M, desarrollado originalmente por hexgrad. Esta versión, publicada por el usuario Lorqa, no modifica los pesos originales: se limita a empaquetar los ficheros que genera la librería FluidAudio tras su instalación local, de modo que un cliente pueda descargar el repositorio en la raíz de modelos y cargarlo directamente, manteniendo una estructura de directorios idéntica entre Hugging Face y ModelScope.

El modelo resuelve el problema de ejecutar síntesis de voz (text-to-speech) de forma local en el ecosistema Apple, aprovechando la Neural Engine (ANE) mediante Core ML. Con solo 82 millones de parámetros, es un modelo muy ligero (el repositorio ocupa 0,4 GB) pensado para inferencia en dispositivo, no para servidores de altas prestaciones.

La relevancia actual radica en su tamaño reducido y su licencia Apache-2.0, que permiten integrarlo en aplicaciones macOS/iOS sin depender de servicios en la nube. Soporta inglés (Kokoro v1.0) y chino (Kokoro v1.1-zh), e incluye un modelo G2P (grafema a fonema) para inglés junto con los diccionarios asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; pesos originales de Kokoro-82M) |
| Parametros totales | 82 millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato Core ML; no se detallan precisiones) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes .mlpackage/.mlmodel dentro de la estructura de directorios) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna en la información proporcionada. El modelo base es hexgrad/Kokoro-82M, un modelo de text-to-speech de 82 millones de parámetros; esta versión Core ML no altera los pesos, solo los empaqueta para su ejecución en Core ML. La model card indica que los ficheros provienen de FluidInference/kokoro-82m-coreml.

La estructura del repositorio incluye tres directorios: `kokoro-82m-coreml/ANE-zh/` con Kokoro v1.1-zh (chino, con modelo de polifonía y 103 paquetes de voces), `kokoro-82m-coreml/ANE/` con Kokoro v1.0 (inglés, 28 paquetes de voces) y `kokoro/` con el modelo G2P de inglés y su diccionario. No se aportan datos sobre el corpus de entrenamiento, número de tokens ni técnicas de ajuste (RLHF/DPO) en la información disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y chino.
- Ejecución en la Neural Engine de Apple mediante Core ML (los directorios se denominan ANE).
- Conversión de grafema a fonema para inglés incluida en el repositorio (`kokoro/`).
- Soporte de múltiples voces: 28 paquetes de voces en inglés y 103 en chino.
- Manejo de polifonía en chino (modelo de caracteres polifónicos incluido en la variante v1.1-zh).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones macOS/iOS: el modelo puede integrarse en apps nativas para narrar texto de interface o documentos, aprovechando la ANE y el formato Core ML sin conexión a internet.
- Audiolibros y contenido largo en inglés: con 28 paquetes de voces, se puede seleccionar una voz consistente y sintetizar párrafos por lotes en local.
- Asistentes de voz para chino: la variante v1.1-zh con 103 voces y manejo de polifonía permite generar respuestas habladas en mandarín dentro de asistentes embebidos.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de accesibilidad en dispositivos Apple, con latencia baja al ejecutarse en el propio dispositivo.
- Preprocesado de datos de voz: generación de locuciones sintéticas para prototipos, pruebas de usabilidad o datasets de audio en inglés y chino.
- Integración en pipelines de FluidAudio: al mantener la estructura de directorios que espera FluidAudio, se puede descargar el repositorio en la raíz de modelos y cargarlo directamente en el cliente.
- Demos y pruebas de concepto multiplataforma: al estar también en ModelScope con la misma estructura, facilita despliegues en entornos que prefieran ese espejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 82 millones de parámetros y el repositorio ocupa 0,4 GB, por lo que el peso en memoria es reducido.
- GPU recomendadas: no aplica en el sentido habitual; está diseñado para la Neural Engine (ANE) de los chips Apple (series M y A) mediante Core ML.
- Cabe en hardware de consumo: sí, en equipos Apple con Neural Engine; no se documentan requisitos mínimos concretos.
- Opciones de despliegue: Core ML y la librería FluidAudio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lorqa/kokoro-82m-coreml | 82 M | zh, en | Core ML | Apache-2.0 | Hugging Face, ModelScope |
| hexgrad/Kokoro-82M | 82 M | en (principal) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | zh | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| FluidInference/kokoro-82m-coreml | 82 M | en, zh | Core ML | no disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino e inglés; no se documentan otros idiomas.
- Es un empaquetado de pesos existentes: no incorpora mejoras ni ajustes respecto a Kokoro-82M original.
- El rendimiento depende de la compatibilidad con Core ML y la Neural Engine; en hardware no Apple no es utilizable directamente.
- No se especifican precisiones de cuantización ni requisitos exactos de memoria, lo que dificulta planificar el despliegue.
- Riesgo de alucinación no aplicable en el sentido de texto generado, pero sí posibles errores de pronunciación, especialmente en polifonía china o nombres propios.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los componentes originales (Kokoro-82M y Kokoro-82M-v1.1-zh) y de las voces incluidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- No se documentan sesgos concretos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Lorqa/kokoro-82m-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base chino: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Origen de los ficheros Core ML: https://huggingface.co/FluidInference/kokoro-82m-coreml
- Librería FluidAudio: https://github.com/FluidInference/FluidAudio
