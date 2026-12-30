# Erik65536/rambler-models

## Resumen

`Erik65536/rambler-models` es un repositorio de empaquetado de dos modelos de reconocimiento automático del habla (ASR) de Cohere: Cohere Transcribe 2.0 y Cohere Transcribe 2.0 Nano. El autor, Erik65536, los redistribuye como archivos `safetensors` únicos para integrarlos en Rambler, una aplicación de dictado local para Windows. No es una versión oficial de Cohere: los pesos son idénticos bit a bit a los originales y solo cambia el empaquetado.

Cada variante se entrega como un único archivo que incrusta `config.json` y `tokenizer.json` en los metadatos del `safetensors`, y omite pesos que Rambler no utiliza (por ejemplo, los de marcas temporales a nivel de palabra). El tamaño del repo es de 5,1 GB, con un archivo Nano de 0,9 GB y un archivo 2B de 4,3 GB. La licencia es Apache 2.0, la misma que los modelos originales.

Su relevancia es limitada pero concreta: facilita el despliegue local de dictado en Windows sin dependencias de librerías estándar de Hugging Face. Para cualquier otro uso, el autor recomienda emplear directamente los archivos oficiales de Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0; arquitectura concreta no detallada en la información) |
| Parametros totales | no disponible (la variante principal se denomina comercialmente "2B"; la cifra exacta no se declara) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en `safetensors`; no se mencionan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo único con `config.json` y `tokenizer.json` embebidos en metadatos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento de estos modelos. Se trata de un fine-tune/repackaging de Cohere Transcribe 2.0 y Cohere Transcribe 2.0 Nano, ambos modelos de reconocimiento automático del habla orientados a transcripción en inglés. El repositorio no documenta número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

La única intervención del autor es de empaquetado: los pesos son los originales sin modificación y se eliminan componentes no usados por Rambler (como los de word timestamps). Los archivos se construyen a partir de commits concretos de los repositorios de Cohere, con hashes SHA-256 verificables (Nano desde `d99838e`, 2B desde `e7a14c4`).

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, orientado a dictado.
- Transcripción de audio a texto en local, sin necesidad de servicios en la nube.
- Dos variantes con compromiso precisión/recursos: Nano (rápida, 1,1 GB de VRAM) y 2B (algo más precisa, 4,3 GB de VRAM).
- Integración con la aplicación Rambler para dictado en Windows.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio adicional.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Dictado en escritorio Windows: Rambler usa estos modelos para convertir voz en texto en tiempo real mientras el usuario escribe en cualquier aplicación; la variante Nano es la predeterminada por su bajo consumo (1,1 GB de VRAM).
- Transcripción local con privacidad: al ejecutarse íntegramente en la máquina del usuario, resulta adecuado para notas de voz, reuniones o documentos que no deben salir del equipo.
- Integración en herramientas de accesibilidad: permite a usuarios con movilidad reducida introducir texto por voz en flujos de trabajo estándar de Windows.
- Dictado en entornos sin conexión: al no requerir API externa, es viable en portátiles o equipos aislados con una GPU modesta.
- Prototipado de pipelines ASR propios: aunque el autor recomienda usar los archivos originales de Cohere para otros usos, el empaquetado en archivo único simplifica experimentos rápidos con `safetensors`.
- Transcripción de clips cortos en aplicaciones de productividad personal (notas, correos, mensajes) donde el inglés es el idioma de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la variante 2B es "algo más precisa" que Nano, sin cifras de WER, MMLU ni otros indicadores.

## Requisitos de hardware

- VRAM estimada: 1,1 GB de memoria gráfica para la variante Nano; 4,3 GB para la variante 2B, según la model card.
- Cabe en GPUs de consumo: la variante Nano encaja en GPUs integradas o de gama de entrada con al menos ~1-2 GB de VRAM; la 2B requiere una GPU con 4,3 GB o más (por ejemplo, RTX 3060 en adelante).
- No se recomienda ninguna GPU concreta (A100, H100, RTX 4090) en la documentación.
- Opciones de despliegue: el repositorio está pensado para Rambler (`rambler.exe` en Windows). Para otros despliegue (vLLM, llama.cpp, Ollama, TGI) no hay soporte declarado; el autor remite a los archivos oficiales de Cohere.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erik65536/rambler-models (Nano) | no disponible | no disponible | en | apache-2.0 | HF, empaquetado para Rambler |
| Erik65536/rambler-models (2B) | ~2B (denominación) | no disponible | en | apache-2.0 | HF, empaquetado para Rambler |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible en la información | apache-2.0 (según el autor) | HF, oficial |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible en la información | apache-2.0 (según el autor) | HF, oficial |

No hay datos de rendimiento comparativo ni de otros modelos ASR de referencia en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un modelo derivado de Cohere, hereda las posibles limitaciones y sesgos de la familia original.
- Riesgo de alucinación: se trata de un modelo ASR; los errores de transcripción en audio ruidoso o acentos no estándar son esperables, aunque no se cuantifican.
- Idiomas: solo inglés, según la etiqueta `language: en`; no se garantiza funcionamiento en castellano u otros idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el autor subraya que este lanzamiento no es oficial de Cohere y que los créditos corresponden a Cohere.
- Empaquetado no estándar: al incrustar `config.json` y `tokenizer.json` en los metadatos y omitir pesos, el repositorio no es directamente utilizable con las librerías habituales de Hugging Face; para esos casos conviene acudir a los repositorios oficiales.
- Sin datos de benchmarks, latencia ni contexto, lo que dificulta evaluar su idoneidad en producción frente a la versión oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Erik65536/rambler-models
- Aplicación Rambler (GitHub): https://github.com/erik65536/rambler
- Modelo base oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Commit de origen Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Commit de origen 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
