# arata-ae/negen-archive

## Resumen

`arata-ae/negen-archive` es un repositorio empaquetado por el desarrollador arata-ae que reúne, en carpetas independientes, conversiones y cuantizaciones de modelos de voz (síntesis de habla, reconocimiento automático de voz y detección de actividad vocal) preparadas para ejecutarse en dispositivo dentro de las aplicaciones de Negen. No es un modelo único, sino un archivo de artefactos: cada carpeta contiene los pesos, su propio README, licencias y avisos, y las aplicaciones fijan un commit del repositorio verificando cada fichero descargado mediante su digest SHA-256.

El repositorio cubre tres familias funcionales: TTS japonés con clonación de voz (Irodori-TTS-v5-Small-MF, en Core ML y GGUF de 8 bits), TTS multilingüe en diez idiomas con clonación de voz (Qwen3-TTS-12Hz en variantes de 0,6B y 1,7B, Core ML de 8 bits), ASR multilingüe (Qwen3-ASR-0.6B en Core ML de 8 bits y Cohere-Transcribe-2.0-Nano en Metal y GGUF) y un modelo ligero de voice activity projection (MaAI-VAP-10Hz, en Core ML y ONNX). El total de parámetros declarados en los metadatos del Hub es de 456.018.823 y el tamaño del repositorio es de 8,4 GB.

Su relevancia radica en que ofrece pesos ya convertidos y cuantizados para Apple Neural Engine, Metal, ONNX Runtime y GGUF, lo que evita al desarrollador tener que reproducir el pipeline de conversión. La licencia es por carpeta (`per-folder`), con componentes MIT y Apache-2.0 según el artefacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea de modelos: transformadores de difusión (Irodori-TTS), modelos de lenguaje de audio (Qwen3-TTS, Qwen3-ASR), encoder-decoder de transcripción (Cohere-Transcribe-2.0-Nano) y modelo de predicción de actividad vocal (MaAI-VAP) |
| Parámetros totales | 456.018.823 en el conjunto del repositorio (metadatos del Hub); por carpeta: Irodori-TTS-v5-Small-MF sin dato desglosado, Qwen3-TTS 0,6B y 1,7B, Qwen3-ASR 0,6B, Cohere-Transcribe-2.0-Nano sin dato desglosado |
| Parámetros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Core ML: 16-bit para el transformador de difusión y el decodificador de Irodori-TTS (Neural Engine), 8-bit para el resto de pesos; Qwen3-ASR Core ML: 8-bit con pesos paletizados; Qwen3-TTS Core ML: 8-bit; Cohere-Transcribe Metal: encoder 8-bit y decoder 4-bit; GGUF: Q8_0 (8-bit); ONNX: 32-bit (MaAI-VAP) |
| Idiomas soportados | ja (idioma declarado en el pipeline); el repositorio declara además ja, en, ko, zh, ar, de, el, es, fr, it, nl, pl, pt, vi. Por componente: Irodori-TTS solo japonés; Qwen3-TTS diez idiomas; Qwen3-ASR 30 idiomas; Cohere-Transcribe-2.0-Nano 14 idiomas |
| Licencia | Otra (`per-folder`): MIT y Apache-2.0 según el componente; enlaces de licencia por carpeta |
| Formato de pesos | Core ML, GGUF, ONNX, Metal (exportación de cohere-metal) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrupa conversiones y cuantizaciones de modelos de terceros. Cada carpeta es una copia o una conversión de un modelo base distinto, sin afiliación ni respaldo de los autores originales. Los modelos base declarados son CohereLabs/cohere-transcribe-2.0-nano, handy-computer/cohere-transcribe-2.0-nano-gguf, Aratako/Irodori-TTS-v5-Small-MF, sakasegawa/Irodori-TTS-v5-Small-MF-GGUF, aufklarer/Qwen3-ASR-CoreML, Qwen/Qwen3-TTS-12Hz-0.6B-Base, Qwen/Qwen3-TTS-12Hz-1.7B-Base, maai-kyoto/vap_tri_kyoto y maai-kyoto/vap_bc_tri.

En cuanto a la técnica, Irodori-TTS-v5-Small-MF es un modelo de síntesis por difusión que genera habla en cuatro pasos y permite clonar una voz; su conversión a Core ML usa precisión de 16 bits en el transformador de difusión y el decodificador para ejecutarse en el Neural Engine, con el resto de pesos en 8 bits, y requiere macOS 15 o posterior. Las conversiones de Qwen3-TTS y Qwen3-ASR emplean pesos de 8 bits (paletizados en el caso de ASR). Cohere-Transcribe-2.0-Nano se exporta con encoder de 8 bits y decoder de 4 bits para Metal en macOS 26 o posterior. MaAI-VAP-10Hz estima, a partir de dos voces, cuándo llega el turno del interlocutor y cuándo un oyente asentiría o emitiría un "mm-hm". No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés en cuatro pasos con clonación de voz (Irodori-TTS-v5-Small-MF, Core ML y GGUF).
- Síntesis de voz en diez idiomas con clonación de voz (Qwen3-TTS-12Hz en variantes de 0,6B y 1,7B).
- Reconocimiento automático de voz en 30 idiomas con identificación del idioma detectado (Qwen3-ASR-0.6B).
- Reconocimiento automático de voz en 14 idiomas (Cohere-Transcribe-2.0-Nano).
- Predicción de actividad vocal a 10 Hz: detección del turno del oyente y de señales de escucha como asentimientos o "mm-hm", con entrada de dos voces (MaAI-VAP-10Hz).
- Ejecución en dispositivo (on-device) en Apple Neural Engine, Metal y ONNX Runtime, y en Windows mediante speech.cpp y transcribe.cpp con pesos GGUF.
- Verificación de integridad de ficheros por SHA-256 en la descarga desde las aplicaciones.
- Soporte de tool calling, agentes, razonamiento multi-paso o visión: no disponible (no aplica a estos artefactos de audio).

## Casos de uso

- Dictado y transcripción local en macOS e iOS: Qwen3-ASR-0.6B-CoreML-8bit (0,90 GB) permite transcribir audio en 30 idiomas en el dispositivo, sin enviar el audio a un servidor, lo que resulta adecuado para aplicaciones de notas de voz o reuniones con requisitos de privacidad.
- Transcripción en Windows: Cohere-Transcribe-2.0-Nano-GGUF-8bit (0,53 GB) se integra en transcribe.cpp para procesar audio en 14 idiomas en equipos sin GPU dedicada, gracias a la cuantización Q8_0.
- Lectura de texto en japonés con voz personalizada: Irodori-TTS-v5-Small-MF-CoreML (1,13 GB) genera habla en cuatro pasos y clona una voz, por lo que sirve para lectores de pantalla o audiolibros en japonés con la voz del propio usuario.
- Asistente de voz multilingüe en el móvil: Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit (0,82 GB) es la variante pequeña pensada para iPhone y permite respuestas habladas en diez idiomas con clonación de voz en iOS 18 o macOS 15.
- Síntesis de voz de mayor calidad en escritorio: Qwen3-TTS-12Hz-1.7B-Base-CoreML-8bit (1,91 GB) ofrece el mismo conjunto de idiomas con un modelo más grande, adecuado para generación de contenido pregrabado donde la latencia no es crítica.
- Gestión de turnos en conversación hablada: MaAI-VAP-10Hz-CoreML (39 MB) o su versión ONNX (41 MB) permiten detectar cuándo el interlocutor va a terminar de hablar y cuándo el oyente mostraría señales de escucha, lo que mejora la naturalidad de agentes de voz en tiempo real.
- Integración en pipelines de aplicaciones con verificación de integridad: las apps fijan un commit del repositorio y comprueban el SHA-256 de cada fichero, lo que permite distribuir modelos cuantizados con control de versiones reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por carpeta según el tamaño declarado: Irodori-TTS-v5-Small-MF-CoreML 1,13 GB; Irodori-TTS-v5-Small-MF-GGUF-8bit 1,65 GB; Qwen3-ASR-0.6B-CoreML-8bit 0,90 GB; Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit 0,82 GB; Qwen3-TTS-12Hz-1.7B-Base-CoreML-8bit 1,91 GB; Cohere-Transcribe-2.0-Nano-Metal-8bit 0,49 GB; Cohere-Transcribe-2.0-Nano-GGUF-8bit 0,53 GB; MaAI-VAP-10Hz-CoreML 39 MB; MaAI-VAP-10Hz-ONNX 41 MB.
- GPU recomendadas: no disponible. Los artefactos Core ML están orientados al Neural Engine de Apple silicon; la variante Metal requiere Apple silicon y macOS 26 o posterior; las variantes GGUF están pensadas para CPU en Windows mediante speech.cpp y transcribe.cpp; la variante ONNX funciona con ONNX Runtime.
- Compatibilidad con GPU de consumo: los modelos de menor tamaño (MaAI-VAP, Cohere-Transcribe-2.0-Nano y Qwen3-TTS-0.6B) caben en equipos de consumo con menos de 2 GB de memoria; no se especifican modelos de GPU concretos (RTX 4090, A100, H100) en la información disponible.
- Opciones de despliegue: Core ML (macOS 15 o posterior para Irodori-TTS y Qwen3-TTS; iOS 18 o macOS 15 para Qwen3-TTS; iOS 17 o macOS 14 para MaAI-VAP; macOS 26 para Cohere-Transcribe Metal), speech.cpp y transcribe.cpp con GGUF en Windows, ONNX Runtime para MaAI-VAP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Irodori-TTS-v5-Small-MF genera en cuatro pasos, dato que condiciona la latencia de síntesis, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF (original) | TTS con clonación de voz | No disponible | Japonés | Pesos originales | MIT y Apache-2.0 |
| Irodori-TTS-v5-Small-MF-CoreML (este repo) | TTS con clonación de voz | 1,13 GB | Japonés | Core ML | MIT y Apache-2.0 |
| Qwen3-TTS-12Hz-0.6B-Base (original) | TTS con clonación de voz | 0,6B | 10 idiomas | Pesos originales | Apache-2.0 |
| Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit (este repo) | TTS con clonación de voz | 0,82 GB | 10 idiomas | Core ML | Apache-2.0 |
| Qwen3-ASR-0.6B (original) | ASR | 0,6B | 30 idiomas | Pesos originales | Apache-2.0 |
| Cohere-Transcribe-2.0-Nano (original) | ASR | No disponible | 14 idiomas | Pesos originales | Apache-2.0 |

La comparativa relevante es frente a los modelos base de los que proceden los artefactos: las versiones de este repositorio son conversiones cuantizadas (8 bits, o 16 bits parciales en Irodori-TTS) con el mismo alcance funcional y de idiomas que sus originales, pero orientadas a ejecución en dispositivo. No se dispone de datos de rendimiento comparativo entre las versiones originales y las cuantizadas.

## Limitaciones y advertencias

- El repositorio no es un modelo único: cada carpeta tiene su propia licencia y sus propios avisos, por lo que el uso comercial debe verificarse componente a componente.
- Los modelos son copias o conversiones de trabajo de terceros, sin afiliación ni respaldo de los autores originales.
- Restricciones de plataforma: las variantes Core ML de Irodori-TTS y Qwen3-TTS requieren macOS 15 o posterior (iOS 18 en el caso de Qwen3-TTS); Cohere-Transcribe-2.0-Nano-Metal requiere macOS 26 o posterior; MaAI-VAP requiere iOS 17 o macOS 14.
- La cuantización a 8 bits (y 4 bits en el decoder de Cohere-Transcribe) puede degradar la calidad de síntesis o transcripción respecto a los pesos originales; no se publican métricas que cuantifiquen esa pérdida.
- Irodori-TTS-v5-Small-MF solo cubre japonés; el resto de idiomas declarados en los metadatos corresponden a otros componentes del repositorio.
- Riesgo de alucinación en ASR: no se documentan tasas de error por idioma ni comportamiento ante audio ruidoso o con solapamiento de voces.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad); no se describen en la información disponible mecanismos de consentimiento o marcas de agua.
- No se detallan requisitos de memoria en tiempo de ejecución ni latencias, por lo que la planificación de producción exige medir en el hardware objetivo.
- El repositorio se actualiza añadiendo carpetas, y las aplicaciones fijan un commit concreto; usar una revisión distinta puede cambiar el conjunto de modelos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arata-ae/negen-archive
- Enlace de licencias: https://huggingface.co/arata-ae/negen-archive/blob/main/README.md#licences
- Sitio de Negen: https://negen.ai
- Modelo base Irodori-TTS-v5-Small-MF: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Modelo base Irodori-TTS-v5-Small-MF-GGUF: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-MF-GGUF
- Modelo base Qwen3-ASR-CoreML: https://huggingface.co/aufklarer/Qwen3-ASR-CoreML
- Modelo base Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base Qwen3-TTS-12Hz-1.7B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base CohereLabs/cohere-transcribe-2.0-nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base handy-computer/cohere-transcribe-2.0-nano-gguf: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Modelo base maai-kyoto/vap_tri_kyoto: https://huggingface.co/maai-kyoto/vap_tri_kyoto
- Modelo base maai-kyoto/vap_bc_tri: https://huggingface.co/maai-kyoto/vap_bc_tri
- Resultado de búsqueda web sin relación con el modelo (foro 52pojie sobre el instalador de 剪映专业版): https://www.52pojie.cn/archiver/tid-2118625.html
