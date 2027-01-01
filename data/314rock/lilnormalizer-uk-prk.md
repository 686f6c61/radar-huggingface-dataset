# 314rock/lilnormalizer-uk-prk

## Resumen

LilNormalizer-uk PRK es una exportación cuantizada del modelo `skypro1111/lilnormalizer-uk` (versión v11), desarrollado originalmente por Serhii Kravchenko y distribuido en formato PRK v1 por 314rock para el runtime P-Run. El modelo resuelve la normalización y verbalización de texto ucraniano destinada a síntesis de voz (TTS): convierte cifras, símbolos y abreviaturas en su forma hablada antes de que un motor TTS genere audio.

Con 12,75 millones de parámetros y un vocabulario de 681 tokens a nivel de carácter/byte, el modelo aplica cuantización post-entrenamiento con SmoothQuant en esquema W4A8, reduciendo el bundle ONNX FP32 de 50,08 MiB a un único archivo de 7,97 MiB (versión Compact) sin degradación de exactitud sobre el conjunto de test de 10.664 frases.

Es relevante ahora porque demuestra un flujo de cuantización extremo (6,28× de reducción) manteniendo exactitud idéntica al modelo FP32, con 35–41 MiB de RAM pico frente a 278,66 MiB de la baseline Python+ONNX Runtime, además de una versión WebAssembly de 231,7 KiB que permite ejecución offline en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base lilnormalizer-uk v11 con CRF de 5×5 y vocabulario de caracteres/bytes; sin confirmar si es transformer completo) |
| Parametros totales | 12,75 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (SmoothQuant, post-training quantization); tambien disponible FP32 en el modelo base |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PRK v1 (contenedor propio de P-Run, archivo unico); el modelo base esta en ONNX y `best.pt` |

## Arquitectura y entrenamiento

El modelo base `skypro1111/lilnormalizer-uk` v11 tiene 12,75 M de parámetros y un vocabulario de 681 tokens de carácter/byte, con un componente CRF de transiciones de 5×5 y weight tying entre las partes `part3.out` y `part3.tok`. Está diseñado específicamente para normalización de texto orientada a TTS en ucraniano.

Esta versión PRK no modifica pesos mediante reentrenamiento ni fine-tuning: solo aplica cuantización post-entrenamiento W4A8 con escalas de activación SmoothQuant calibradas exclusivamente sobre filas de validación. La evaluación se realizó una única vez sobre el split de test congelado de 10.664 filas. Se emplea batching acotado de 8 spans en la Parte 3 y una caché KV de crecimiento dinámico in-place que el autor declara bit-idéntica a la decodificación en batch completo.

## Capacidades

- Normalización y verbalización de texto en ucraniano para entrada de motores TTS.
- Conversión de dígitos (con buen rendimiento especial en rangos de 4 a 13 dígitos), símbolos y abreviaturas a forma hablada.
- Detección de regiones a normalizar mediante CRF con baja tasa de falsos positivos: 0,000 % en negativos limpios y 0,099 % en negativos díficiles.
- Soporte bilingüe ucraniano/inglés (el inglés aparece en frases no retenidas y retenidas del dataset).
- Ejecución offline en binario nativo Rust (P-Run) y en WebAssembly para navegador.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio.

## Casos de uso

- Preprocesado de texto para TTS en producción: normalizar cifras, abreviaturas y símbolos antes de enviar el texto al sintetizador, con latencia de ~12,5 ms por frase en un solo hilo.
- Asistentes de voz offline en dispositivos embebidos: el peso de 7,97 MiB y 35–41 MiB de RAM pico lo hacen viable en hardware de bajo consumo sin GPU.
- Aplicaciones web offline: el módulo WASM de 231,7 KiB permite normalizar texto en navegador sin servidor, con ~50 ms p50 en modo relaxed-simd.
- Pipelines de accesibilidad: verbalización de documentos con números y fechas para lectores de pantalla en ucraniano.
- Atención al cliente automatizada en ucraniano: normalización de textos antes de síntesis en IVRs y call centers, reduciendo el coste de infraestructura frente a soluciones ONNX FP32 (6,8–7,9× menos RAM).
- Integración en motores TTS de código abierto (HolosTTS u otros): sustitución del bundle ONNX por un único archivo PRK con arranque en frío de 3,5 ms (72× más rápido).
- Sistemas de navegación y lectura de cifras: el 95,46 % de exactitud en rangos de 4–13 dígitos lo hace adecuado para verbalizar importes, años y coordenadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (dataset `skypro1111/lilnormalizer-uk-dataset`, test de 10.664 filas):

| Metrica | Valor |
|---|---|
| Sentence Exact Match — All (P-Run Compact W4A8) | 83,33 % |
| Sentence Exact Match — Non-Heldout EN | 96,67 % |
| Sentence Exact Match — Held-Out Unseen EN | 65,54 % |
| Sentence Exact Match — 4–13 Digits | 95,46 % |
| Clean Negative FPR | 0,000 % |
| Hard Negative FPR | 0,099 % |

Comparativa de rendimiento medida por el autor frente al modelo base ONNX FP32:

| Configuracion | Tamano archivo | RAM pico | Carga en frio | Val250 1t (media) | Val250 4t (media) | Test EM All |
|---|---:|---:|---:|---:|---:|---:|
| ONNX FP32 (3 grafos) | 50,08 MiB | 278,66 MiB | 251,4 ms | 39,49 ms | 25,42 ms | 83,33 % |
| P-Run FP32 (`best.pt`) | 48,67 MiB | 76,11 MiB | 14,0 ms | 24,67 ms | 20,20 ms | — |
| P-Run Compact W4A8 | 7,97 MiB | 35,15 MiB | 3,5 ms | 12,55 ms | 10,70 ms | 83,33 % |

Datos adicionales del autor: 231,7 KiB de módulo WASM con 34,1–39,8 MiB de memoria lineal, 7,5–8,9 ms de carga y 50,1–51,7 ms p50; paridad nativa 250/250 (100,00 %) en Quality y Compact.

## Requisitos de hardware

- VRAM: el modelo corre en CPU sin GPU; no se documenta huella VRAM.
- RAM pico estimada: 35,15–40,75 MiB en las variantes Compact/Balanced según el autor.
- GPU recomendadas: no aplica; el runtime P-Run es CPU-only.
- Cabe en cualquier ordenador consumer y en dispositivos embebidos; también en navegador vía WASM.
- Opciones de despliegue: P-Run (binario Rust), módulo WebAssembly; el modelo base admite ONNX Runtime (CPUExecutionProvider).
- Latencia estimada: ~12,55 ms (1 hilo) y ~10,70 ms (4 hilos) por frase en Ryzen 9 5950X; throughput no documentado explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 314rock/lilnormalizer-uk-prk (este) | 12,75 M | no disponible | PRK v1 | Apache 2.0 | W4A8, 7,97 MiB, offline, WASM |
| skypro1111/lilnormalizer-uk (base) | 12,75 M | no disponible | ONNX + `best.pt` | Apache 2.0 | FP32, 48–50 MiB, referencia oficial |
| 314rock/lilstressor-uk-prk | no disponible | no disponible | PRK v1 | no disponible | Tarea distinta (estrés prosódico), mismo formato |
| 314rock/holostts-prk | no disponible | no disponible | PRK v1 | no disponible | Motor TTS, tarea distinta |

No se han identificado modelos alternativos de normalización de texto ucraniano para TTS con datos públicos comparables en la información disponible.

## Limitaciones y advertencias

- La exactitud en frases EN retenidas y no vistas cae al 65,54 %, frente al 96,67 % en frases no retenidas: el modelo generaliza peor a entradas fuera de distribución.
- El formato PRK v1 requiere una versión futura de P-Run; los binarios `p-run v0.1.0-alpha` solo cargan modelos TTS y no pueden ejecutar este modelo.
- Los benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- No se documentan sesgos específicos, pero el dominio es estrecho (normalización de texto), por lo que no debe usarse como generador de texto general.
- Riesgo de alucinación no evaluado; el modelo produce transformaciones deterministas sujetas a CRF, pero fuera de dominio la salida puede degradarse.
- Licencia Apache 2.0 permite uso comercial con atribución y avisos de licencia; no se declaran restricciones adicionales.
- La model card advierte que no se realizó fine-tuning ni alteración sobre ningún benchmark de test; la calibración usó solo validación.

## Enlaces

- Hugging Face: https://huggingface.co/314rock/lilnormalizer-uk-prk
- Modelo base: https://huggingface.co/skypro1111/lilnormalizer-uk
- Repositorio base en GitHub: https://github.com/skypro1111/lilnormalizer-uk
- Runtime P-Run: https://github.com/314rock/P-Run
- Modelo relacionado LilStressor PRK: https://huggingface.co/314rock/lilstressor-uk-prk
- Modelo relacionado HolosTTS PRK: https://huggingface.co/314rock/holostts-prk
- Dataset: skypro1111/lilnormalizer-uk-dataset
