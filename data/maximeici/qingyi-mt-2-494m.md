# maximeIci/QingYi-MT-2-494M

## Resumen

QingYi-MT 2 · 494M es un modelo de traduccion automatica bidireccional chino-ingles desarrollado por Maxime Paul Le Besnerais (usuario maximeIci en Hugging Face). Entrena desde cero con una arquitectura encoder-decoder de tipo transformer (24 capas de encoder y 8 de decoder) y 494 millones de parametros, pero con una particularidad clave: sus pesos lineales son ternarios (-1, 0, +1), lo que comprime el modelo completo en un archivo de solo 138,6 MB y 0,3 GB de repositorio.

Resuelve la traduccion offline en CPU sobre dispositivos arm64 (ademas de macOS y Linux), sin necesidad de GPU, mediante un runtime propio en C++17 que desempaqueta los pesos ternarios (cinco trits en un byte, 243 combinaciones) y usa busquedas en tabla NEON con productos escalares enteros. La relevancia actual reside en su enfoque "BitNet-style" aplicado a traduccion en dispositivo y en una evaluacion transparente que documenta una correccion de diciembre de 2026 por solapamiento entre IWSLT17 y TED2020 en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (24 capas encoder, 8 capas decoder) |
| Parametros totales | 494 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 508 piezas de entrada y 256 pasos de generacion |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, +1), empaquetado de 5 trits por byte |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Formato binario propio empaquetado; runtime C++17 requerido (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de 24 y 8 capas respectivamente, con vocabulario compartido de 48K tokens generado con SentencePiece. Lo diferencial son los pesos lineales: la mayoria son ternarios (-1, 0, +1), y cinco de ellos se empaquetan en un solo byte (3^5 = 243 combinaciones), lo que reduce drasticamente el tamano del archivo a 138,6 MB. El runtime de referencia en C++17 usa busquedas en tabla NEON para desempaquetar y productos escalares enteros para aplicarlos; existe ademas un kernel acelerado (`turbo`) separado para Android que no viene habilitado por defecto.

El entrenamiento se organizo en dos etapas (Stage 1 y Stage 2). En Stage 1, cerca del 64% de los pares provienen de FineTranslations con ingles traducido por maquina. Ambas etapas incluyen 325.539 pares sinteticos o revisados, con datos de Qwen y MiMo y un subconjunto menor de destilacion atribuido a DeepSeek y Mistral. El export "final" es un promedio de tres checkpoints de Stage 2 seguido de cuantizacion ternaria; el export "base" es el modelo de Stage 1 antes de adaptacion al dominio. Una auditoria interna detecto 106 de 4.000 pares de validacion en Stage 2, lo que afecta la interpretacion del early stopping y del loss de validacion. Solo se publican los exports de inferencia; no hay checkpoints de precision completa ni estados del optimizador.

## Capacidades

- Traduccion bidireccional chino-ingles e ingles-chino.
- Traduccion offline en CPU, sin dependencia de red ni GPU.
- Inferencia con decodificacion por haz (beam 2 por defecto) o greedy (`--beam 1`).
- Ejecucion en arm64 (NEON), macOS y Linux mediante el runtime C++17.
- Manejo de chino simplificado; para chino tradicional el benchmark reportado requiere conversion previa con OpenCC.
- Entrada de un segmento de hasta 508 piezas de entrada y generacion de hasta 256 pasos.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento dedicado.

## Casos de uso

- Traduccion de menus, letreros y carteles chinos en aplicaciones moviles: el modelo cabe en 138,6 MB y corre en CPU arm64 sin GPU, ideal para apps de reconocimiento de texto en viajes.
- Aplicaciones de traduccion sin conexion en Android: el repositorio incluye kernels NEON accesibles desde el runtime turbo para integrar en apps nativas.
- Traduccion de frases cotidianas en asistentes personales: adecuado para textos breves (hasta 508 piezas) del dia a dia gracias a su rendimiento en el conjunto EverydayZh-700.
- Traduccion offline en entornos con conectividad restringida o requisitos de privacidad, como hospitales, comisarias o zonas rurales, donde enviar texto a un servicio en la nube no es viable.
- Prototipado y evaluacion academica de modelos ternarios: el proyecto incluye runtime, informe tecnico y datos de auditoria reproducibles, lo que sirve como base para investigar cuantizacion 1,58 bits en traduccion.
- A/B testing de arquitectura de transformer encoder-decoder pequenos en CPU: los exports "base" y "final" permiten ablaciones de adaptacion al dominio con la misma arquitectura.
- Traduccion en dispositivos embebidos con compilacion cruzada: al usar C++17 y CMake 3.16+, es factible empaquetarlo en Raspberry Pi u otros SBC.

## Benchmarks y rendimiento

Resultados reportados por el autor (BLEU macro / COMET-22 x 100 sobre seis tests publicos de WMT, IWSLT y FLORES; EverydayZh con BLEU medio por direccion):

| Export | Publico seis (7.915) | Filtrado (7.747) | EverydayZh-850 | Filtrado (846) |
|---|---|---|---|---|
| Base | 30,81 / 82,08 | 30,85 / 82,08 | 41,73 | 41,68 |
| Final | 30,66 / 82,03 | 30,68 / 82,02 | 42,19 | 42,14 |

En Trad150, el export Final obtuvo 35,23 BLEU con conversion OpenCC a chino simplificado, frente a 22,62 con entrada tradicional sin conversion. Nota: la evaluacion fue corregida el 30 de diciembre de 2026 al detectar 84 de 1.459 pares IWSLT17 incluidos en ejemplos largos de TED2020, y cuatro ejemplos de EverydayZh tambien coincidian con entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible (el runtime es solo CPU; no se documenta ejecucion en GPU).
- El archivo de pesos ocupa 138,6 MB; las dos variantes completas suman aproximadamente 280 MB.
- Cualquier CPU moderna x86 o ARM64 con al menos ~500 MB de RAM libre puede ejecutar inferencia en CPU.
- Opciones de despliegue: runtime C++17 de referencia incluido en `runtime/`, kernels NEON acelerados en `turbo/` (Android), wrapper de Python (`translate.py`) y biblioteca `huggingface_hub` para descargar los pesos.
- Latencia y throughput: no disponible (el modelo card indica que la velocidad en CPU varia y remite al informe tecnico para mediciones en dispositivo).
- Herramientas como vLLM, llama.cpp, Ollama o TGI no son compatibles al empregear un formato binario propio.

## Comparativa con modelos similares

No dispone de comparativa directa publicada por el autor. Como orientacion general:

| Modelo | Parametros | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|
| QingYi-MT 2 · 494M | 494M | 508 piezas | MIT | custom binario | weights ternarios, CPU |
| Helsinki-NLP/opus-mt-zh-en | ~77M | ~512 tokens | Apache-2.0/CC-BY | safetensors | traduccion, sin ternario |
| NLLB-200-distilled-600M | 600M | 512 tokens | CC-BY-NC-4.0 | safetensors | 200 idiomas, peso normal FP32 |
| M2M100-418M | 418M | 512 tokens | MIT | safetensors | 100 idiomas, peso normal |

Los dos modelos de Meta y los Opus-MT publican puntos de referencia habituales, pero sus datos no estan en la informacion disponible para este articulo y no se han incluido numeros inventados.

## Limitaciones y advertencias

- Disenado solo para pasajes breves de chino e ingles de uso cotidiano; no es apto para dominios tecnicos especializados sin evaluacion previa.
- Puede alterar identificadores literales, digitos, nombres, negaciones e instrucciones; el autor recomienda conservar el texto original y verificar traducciones criticas.
- En chino tradicional, sin conversion OpenCC el BLEU cae de 35,23 a 22,62, por lo que el wrapper no convierte automaticamente y degrada el rendimiento.
- La auditoria interna detecto 106 de 4.000 pares de validacion presentes en el entrenamiento de Stage 2, lo cual afecta al early stopping y al loss de validacion.
- EverydayZh-700 se uso para seleccionar el modelo, por lo que las cifras en ese conjunto describen rendimiento en desarrollo, no en test independiente.
- La correccion de datos solapados de diciembre de 2026 muestra que los benchmarks pueden variar con cambios de filtrado.
- No se dispone de checkpoints de precision completa ni estados del optimizador.
- El formato binario propio obliga a usar el runtime C++17; no es interoperable con ecosistemas estandar de inferencia.
- El modelo no incluye mecanismos de seguridad ni filtros de contenido; no se documenta entrenamiento con RLHF/DPO.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/maximeIci/QingYi-MT-2-494M
- Informe tecnico: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/REPORT.md
- Licencia MIT: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/LICENSE
- Checksums: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/SHA256SUMS
- Metadatos de citacion: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/CITATION.cff
- Puntuaciones por slice: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/per_slice_scores.csv
- Auditoria: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/audit/README.md
- Exclusions: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/audit/exclusions.csv
- Sensitivity: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/audit/sensitivity.csv
-README en chino: https://huggingface.co/maximeIci/QingYi-MT-2-494M/blob/main/README_zh.md
- Dataset EverydayZh-700: https://huggingface.co/datasets/maximeIci/EverydayZh-700
