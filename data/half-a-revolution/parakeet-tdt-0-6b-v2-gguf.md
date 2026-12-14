# Half-a-Revolution/parakeet-tdt-0.6b-v2-gguf

## Resumen

Parakeet TDT 0.6B v2 (GGUF Q4_K_M) es una reproducción cuantizada del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v2` de NVIDIA, convertido a formato GGUF por el usuario handy-computer para su uso con el runtime transcribe.cpp. Este repositorio concreto es un espejo byte a byte de esa conversión, publicado por Half-a-Revolution para que su aplicación de notas lnxy pueda descargar el único fichero que necesita su dictado en dispositivo (Mac, iPhone e iPad, ejecutado sobre Metal).

El modelo resuelve el problema de la transcripción de voz a texto en inglés con un tamaño contenido: 617.869.958 parámetros almacenados en un fichero de 475.491.840 bytes tras la cuantización Q4_K_M. Al estar empaquetado en GGUF y pensado para transcribe.cpp, está orientado a inferencia local en hardware de consumo, no a despliegues en servidor con GPUs de datacenter.

La relevancia de este repositorio es de distribución más que de investigación: fija un commit concreto y publica el SHA-256 del fichero para que las aplicaciones cliente verifiquen su integridad antes de cargarlo. No aporta pesos nuevos ni reentrenamiento; la model card indica explícitamente que los pesos no se han reentrenado ni ajustado, solo se han renombrado y reorganizado los tensores y se han almacenado a menor precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; la model card no detalla la arquitectura interna) |
| Parámetros totales | 617.869.958 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única variante en este repositorio) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-0.6b-v2-Q4_K_M.gguf`, 475.491.840 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. La nomenclatura "TDT" del nombre corresponde a la familia de modelos Parakeet de NVIDIA, pero la model card de este repositorio no describe capas, mecanismos de atención ni configuración del encoder/decoder. Para los detalles de entrenamiento, datos utilizados y evaluación, la model card remite a la model card original de `nvidia/parakeet-tdt-0.6b-v2`.

Respecto a la conversión, el `NOTICE` de handy-computer conservado en este repositorio indica que el proceso consistió en renombrar y reorganizar los tensores y almacenarlos a precisión reducida (Q4_K_M). No hubo reentrenamiento ni fine-tuning. La model card advierte que la cuantización puede costar algo de precisión frente al modelo completo.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en inglés.
- Transcripción de audio a texto mediante el runtime transcribe.cpp.
- Ejecución en dispositivo sobre Metal (macOS, iOS/iPadOS según el caso de uso descrito por el autor del espejo).
- Verificación de integridad del fichero mediante SHA-256 antes de la carga.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio más allá de ASR, ni modo thinking.

## Casos de uso

- Dictado en aplicaciones de notas: es exactamente el escenario para el que existe este espejo; la app lnxy carga el GGUF Q4_K_M con transcribe.cpp sobre Metal en Mac, iPhone e iPad para transcribir voz en local sin enviar audio a un servidor.
- Transcripción local con requisitos de privacidad: al ejecutarse en dispositivo con un fichero de menos de 500 MB, permite procesar audio sin salir del equipo, adecuado para entornos con datos sensibles.
- Distribución reproducible en aplicaciones cliente: el repositorio fija un commit y publica el SHA-256, de modo que un cliente puede descargar siempre el mismo fichero verificado, lo que simplifica el control de versiones del modelo en producción.
- Subtitulado y notas de reuniones en inglés: el modelo transcribe audio en inglés, por lo que encaja en flujos de generación de actas o subtítulos para contenido en ese idioma.
- Prototipado de ASR en hardware de consumo: al estar en GGUF y pesar menos de 0,5 GB, permite experimentar con transcripción local en equipos sin GPU de datacenter.
- Integración en pipelines de aplicaciones Apple: el uso documentado sobre Metal lo hace adecuado para apps nativas de macOS/iOS que necesiten dictado sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero Q4_K_M ocupa 475.491.840 bytes (aproximadamente 0,44 GiB), por lo que la huella de pesos es inferior a 0,5 GB.
- GPU recomendadas: no disponible. El caso de uso documentado es ejecución sobre Metal en Mac, iPhone e iPad.
- GPU de consumo: por el tamaño del fichero (menos de 0,5 GB) es plausible en hardware de consumo, aunque la información disponible no confirma modelos concretos.
- Opciones de despliegue: transcribe.cpp (runtime para el que está empaquetado). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe.
- La cuantización Q4_K_M puede reducir ligeramente la precisión frente al modelo completo, según advierte la propia model card.
- Este repositorio es un espejo sin cambios; las limitaciones, sesgos y riesgos de alucinación del modelo original se aplican íntegramente y deben consultarse en la model card de NVIDIA.
- La licencia es CC-BY-4.0: permite uso comercial con atribución a NVIDIA y a los autores de la conversión; debe conservarse la atribución y el aviso de licencia.
- No se implica respaldo de los autores originales por parte de este espejo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy específico y poca validación comunitaria independiente.
- No hay información sobre longitud de contexto de audio, latencia ni comportamiento en acentos o audio ruidoso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Half-a-Revolution/parakeet-tdt-0.6b-v2-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Conversión GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v2-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicación lnxy: https://halfarevolution.com
