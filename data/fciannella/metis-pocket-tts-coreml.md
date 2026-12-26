# fciannella/metis-pocket-tts-coreml

## Resumen

Metis Pocket TTS para Core ML es una exportación del modelo de síntesis de voz Kyutai Pocket TTS a formato Core ML, realizada por Flashlit (publicada por fciannella) para ejecución en dispositivos Apple. El repositorio incluye grafos Core ML por idioma, un inventario `bundle.json` con tamaños en bytes y digestos SHA-256, y voces predefinidas derivadas de las referencias proporcionadas por Kyutai.

El modelo base es `kyutai/pocket-tts`, un sistema text-to-speech ligero orientado a inferencia local. Esta exportación mantiene los pesos aprendidos sin cambios y sustituye partes del grafo (prefill de 48 tokens, aproximación de GELU) para adaptarlo al runtime Core ML. El repositorio ocupa 1,3 GB y cubre siete idiomas: inglés, italiano, francés, alemán, español, portugués y neerlandés.

Su relevancia radica en que permite síntesis de voz en el dispositivo sin depender de servicios en la nube, con un runtime específico (Phonon) descrito en las notas de conversión incluidas en el repositorio. La licencia es CC BY 4.0, con restricciones explícitas sobre el uso de voces y la suplantación de identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) exportada a Core ML; arquitectura interna del modelo base no detallada |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Prefill de 48 tokens en el grafo Core ML; contexto total no disponible |
| Tipos de cuantizacion | Cuantizado respecto al modelo base (tag `base_model:quantized:kyutai/pocket-tts`); niveles concretos no disponibles |
| Idiomas soportados | Inglés, italiano, francés, alemán, español, portugués y neerlandés (7 idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (grafos `.mlmodel`/`.mlpackage` por idioma) con inventario `bundle.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza text-to-speech. La exportación a Core ML incluye un grafo de prefill de 48 tokens y una aproximación de la función GELU, lo que indica un diseño autorregresivo o de transformers adaptado para ejecución en dispositivos Apple. Los pesos aprendidos no se han modificado durante la conversión.

No se dispone de datos sobre el volumen de entrenamiento, la composición del dataset, ni sobre procesos de RLHF o DPO. El modelo base proporciona las voces de referencia originales (se derivan de las referencias de Kyutai), pero solo se distribuyen siete voces predefinidas: no se incluyen grabaciones personales ni perfiles de usuario.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas europeos.
- Exportación para inferencia en el dispositivo mediante Core ML y el runtime Phonon.
- Grafos Core ML específicos por idioma, con inventario de integridad (SHA-256).
- Prefill de 48 tokens como optimización de latencia/rendimiento.
- Voces predefinidas (siete prompts de voz incluidos).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión o audio de entrada.

## Casos de uso

- Lectura en voz alta en aplicaciones iOS/macOS: la exportación Core ML permite añadir narración local a una app sin red ni API externa, usando el runtime Phonon sobre grafos optimizados para Apple Silicon.
- Accesibilidad: conversión de texto a audio para usuarios con discapacidad visual o dificultades de lectura, con latencia reducida al no requerir conexión.
- Auditoría de integridad de artefactos: el `bundle.json` con tamaños y SHA-256 permite verificar que los grafos de voz no han sido alterados antes del despliegue.
- Generación de audio multilingüe en aplicaciones offline: los siete idiomas permiten alternar locales sin descargar modelos adicionales por servicio.
- Prototipado de asistentes de voz embebidos: el tamaño de 1,3 GB y el empaquetado por idioma facilitan embeber solo el idioma necesario en una app.
- Evaluación de modelos TTS locales: investigadores pueden comparar rendimiento de Kyutai Pocket TTS frente a alternativas en un entorno reproducible (runtime Core ML + inventario con digestos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete ocupa 1,3 GB en disco; la memoria en tiempo de inferencia depende del runtime Core ML y del dispositivo, no documentada.
- GPU recomendadas: no disponibles; el formato Core ML está orientado a Apple Silicon y al motor Neural Engine de Apple.
- Dispositivos consumer: en teoría cualquier dispositivo Apple compatible con Core ML y el runtime Phonon; no se especifican, como requisito de cómputo mínimo, la NPU/Neural Engine, el modelo de Apple Silicon ni la versión mínima del sistema operativo. No hay datos para GPU NVIDIA (A100, H100, RTX 4090).
- Opciones de despliegue: Core ML en dispositivos Apple mediante el runtime Phonon (descrito en `Pocket-TTS-Notice.txt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS con exportación Core ML ni datos de rendimiento que permitan compararse.

## Limitaciones y advertencias

- Riesgo de alucinación y artefactos de prosodia propios de los sistemas TTS; no se documenta ninguna mitigación específica.
- Solo se incluyen siete voces predefinidas; no hay clonación de voz ni perfiles de usuario.
- Idiomas limitados a siete; no se especifica cobertura de dialectos ni calidad por idioma.
- Restricciones de licencia: CC BY 4.0 exige atribución. Además, el modelo card pide usar las voces con autorización y prohíbe la suplantación de identidad o presentar audio generado como grabación real. El uso comercial debe cumplir esas condiciones.
- No hay aval implícito de Kyutai ni de los hablantes originales.
- Dependencia de un runtime específico (Phonon) y de Core ML, lo que limita la portabilidad fuera del ecosistema Apple.
- El modelo transcribe las etiquetas estándar de razonamiento; no aplica a este caso de TTS.
- La exportación requiere reproducir las rutas relativas y el inventario `bundle.json` para preservar la integridad de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fciannella/metis-pocket-tts-coreml
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Revisión del modelo base: https://huggingface.co/kyutai/pocket-tts/tree/db04f0e653473e5c7333c69686ac92b7460b0c1d
- Model card original: credits/MODEL-CARD.md (dentro del repo)
- Licencia CC BY 4.0: credits/CC-BY-4.0.txt (dentro del repo)
- Créditos de origen: credits/NOTICE.html (dentro del repo)
- Notas de conversión y runtime Phonon: Pocket-TTS-Notice.txt (dentro del repo)
- Inventario de integridad: bundle.json por idioma (dentro del repo)
