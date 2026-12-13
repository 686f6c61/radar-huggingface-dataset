# hdae/karume-irodori-v4.1-small-mf

## Resumen

Karume Irodori-TTS v4.1 Small MF es una distribución de síntesis de voz (text-to-speech) en japonés que empaqueta el modelo Irodori-TTS v4.1 Small MF de Aratako en el formato de contenedor del runtime de inferencia WebGPU Karume (`.krm`). No se trata de un modelo nuevo, sino de una conversión no oficial de los pesos originales a un contenedor con grafo embebido que puede ejecutarse directamente en el navegador, en Node (con una implementación de WebGPU) y en Deno, sin depender de Python ni de CUDA.

El sistema encadena nueve grafos: un backbone ModernBERT japonés (`sbintuitions/modernbert-ja-310m`) para la codificación del texto, proyectores de condición de texto y caption, un codificador de latentes de referencia para clonación de voz, un predictor de duración, un DiT dividido en dos grafos (`dit_context` para claves/valores de condicionamiento y `dit` para un forward por paso de muestreo) y el códec DACVAE (`Aratako/Semantic-DACVAE-Japanese-32dim`) como decodificador y codificador de audio. La destilación MeanFlow del modelo original elimina las ramas de classifier-free guidance, de modo que cada paso de muestreo requiere una sola evaluación condicional del DiT.

Su relevancia radica en que traslada un pipeline TTS japonés con clonación de voz a un entorno puramente web y multiplataforma (WebGPU), con cuantización de pesos a f32/f16/i8 y decodificación por teselas para respetar el límite por defecto de 128 MiB de buffer de almacenamiento de WebGPU. La licencia MIT de todos los componentes facilita su uso comercial, aunque el alcance idiomático se limita al japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con backbone ModernBERT, proyectores de condición, codificador de hablante, predictor de duración, DiT destilado con MeanFlow y códec DACVAE |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f32, f16, i8 (series por componente) |
| Idiomas soportados | japonés |
| Licencia | MIT |
| Formato de pesos | contenedor Karume `.krm` (secuencia de partes; la primera lleva grafo y descriptores); no legible por la implementación upstream |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Irodori-TTS v4.1 Small MF: un modelo de difusión (DiT) destilado con MeanFlow a partir de un profesor v4.1-Small basado en flow matching congelado. Durante la destilación se añadió un embedding de longitud de intervalo al DiT estudiante y se entrenó todo el DiT para predecir la velocidad media del profesor; los codificadores de condición y el predictor de duración permanecieron congelados. El classifier-free guidance se incorporó en los objetivos del profesor, por lo que en inferencia MeanFlow basta una evaluación condicional del DiT por paso, sin evaluaciones CFG separadas.

La cadena de inferencia consta de nueve grafos: backbone ModernBERT japonés (fine-tune de `sbintuitions/modernbert-ja-310m`), proyectores `text_proj` y `caption_proj`, codificador de latentes de referencia `speaker`, predictor `duration`, DiT partido en `dit_context` (claves/valores de condicionamiento, una vez por generación) y `dit` (un forward por paso), y el códec DACVAE como `codec_decoder` y `codec_encoder`. El decodificador se ejecuta por teselas para caber en GPUs con el límite por defecto de 128 MiB de storage buffer, y el teselado es bit-exacto frente a una decodificación de una sola pasada. El codificador de voz no está teselado, por lo que referencias largas pueden exceder ese límite. No se dispone de datos sobre volumen de tokens de entrenamiento ni composición del dataset en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto en japonés: `generate()` devuelve muestras mono en f32 a la frecuencia de muestreo del códec, listas para `encodeWav`.
- Clonación de voz bidireccional: la referencia de hablante puede pasarse como audio mono f32 (convertido a latente DACVAE mediante `codec_encoder`) o directamente como latente.
- Ejecución en navegador, Node (con implementación WebGPU) y Deno mediante el runtime Karume.
- Decodificación por teselas con resultado bit-exacto respecto a la decodificación de una sola pasada.
- Control de duración mediante el predictor `duration`.
- Condicionamiento por caption a través de `caption_proj`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado en TTS.
- Sin capacidades de visión, audio de entrada general ni modo de razonamiento.

## Casos de uso

- Lectura por voz de contenidos web en japonés: el modelo puede integrarse en el navegador vía WebGPU para narrar artículos o interfaces sin enviar texto a un servidor, gracias a la ejecución local del contenedor `.krm`.
- Clonación de voz para doblaje de vídeos cortos: se pasa una muestra de referencia en mono f32 a 48 kHz y el `codec_encoder` genera el latente que condiciona la síntesis, adecuado para producciones con un hablante fijo.
- Asistentes conversacionales japoneses en el cliente: la inferencia en Node o Deno permite generar respuestas habladas en aplicaciones de escritorio o servicios edge sin GPU dedicada.
- Accesibilidad en aplicaciones web: lectura de texto para usuarios con discapacidad visual en japonés, ejecutándose en el propio dispositivo y evitando dependencias de APIs externas.
- Prototipado rápido de voces sintéticas: el pipeline `irodori/1` y el manifiesto `karume.json` permiten montar demos en el navegador con el exportador `karume/0.25.0` sin reentrenar.
- Generación de audio para contenido educativo o de e-learning en japonés: el control de duración y el condicionamiento por caption permiten ajustar la locución a segmentos concretos.
- Pruebas de integración en CI/CD de pipelines TTS: al ser un contenedor con grafo embebido y pesos cuantizados, se puede validar la salida de audio de forma reproducible en entornos sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 2,9 GB y los pesos se almacenan en f32/f16/i8, por lo que la huella depende del componente y de la serie de cuantización elegida.
- El decodificador está teselado para respetar el límite por defecto de 128 MiB de storage buffer de WebGPU, lo que permite ejecución en GPUs con ese límite.
- GPUs recomendadas: no disponible; el diseño apunta a cualquier GPU con soporte WebGPU (navegador, Node o Deno).
- Compatibilidad con GPU de consumo: probable en GPUs con WebGPU, pero no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: runtime Karume (navegador, Node con implementación WebGPU, Deno); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hdae/karume-irodori-v4.1-small-mf | no disponible | no disponible | japonés | MIT | `.krm` (Karume) |
| Aratako/Irodori-TTS-v4.1-Small-MF | no disponible | no disponible | japonés | MIT | pesos originales (no `.krm`) |
| Aratako/Irodori-TTS-v4.1-Small | no disponible | no disponible | japonés | MIT | pesos originales (profesor RF) |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de rendimiento ni de parámetros para contrastar con alternativas TTS de otros autores.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- El audio de referencia debe estar ya a 48 kHz: no hay remuestreador y una frecuencia distinta se rechaza en lugar de convertirse silenciosamente.
- El `codec_encoder` no está teselado, por lo que una referencia larga puede superar el límite por defecto de 128 MiB de storage buffer.
- El contenedor `.krm` no es legible por la implementación upstream; requiere el runtime Karume y el pipeline `irodori/1`.
- Conversión no oficial: no está afiliada ni respaldada por Aratako ni por SB Intuitions.
- Los pesos están cuantizados (f32/f16/i8), lo que puede introducir diferencias respecto al checkpoint original.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo TTS, el riesgo se traslada a pronunciación y prosodia incorrectas.
- Licencia MIT en todos los componentes, lo que permite uso comercial; el códec deriva de `facebook/dacvae-watermarked` (Apache 2.0) y su licencia se incluye en `LICENSE.md`.
- Sin datos publicados de benchmarks, latencia ni throughput para evaluar calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdae/karume-irodori-v4.1-small-mf
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Profesor: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Backbone de texto: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Códec original: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese
- Códec base de Facebook: https://huggingface.co/facebook/dacvae-watermarked
- Contenedores de componentes: https://huggingface.co/hdae/karume-irodori-v4-small
- Repositorio de implementación: https://github.com/Aratako/Irodori-TTS
