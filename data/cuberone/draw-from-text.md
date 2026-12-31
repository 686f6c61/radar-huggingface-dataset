# cuberone/Draw-from-Text

## Resumen

Draw-from-Text es un paquete de artefactos de inferencia publicado por el usuario cuberone para la herramienta "Draw from Text" de la aplicación Dabbed en macOS con Apple silicon. El modelo convierte una descripción textual corta (por ejemplo "a bicycle", "un chat" o "一只猫") en un dibujo de líneas vectoriales generado localmente, sin salida a la red tras la descarga inicial.

Técnicamente combina un codificador de texto SigLIP 2 Base multilingüe (torre de texto derivada de `Veritone/siglip2-base-patch16-224-text`) con un decodificador generativo de trazos Penling v3 (derivado de `sirish27/penling`, a su vez basado en PenGPT). La torre de texto se cuantiza en INT4 y se proyecta de 768 a 1152 dimensiones para condicionar la generación de hasta 368 tokens de trazo en el vocabulario de Quick, Draw!.

El paquete ocupa 0,3 GB y suma 272.730.478 bytes entre sus seis ficheros. Su relevancia es limitada: se trata de una redistribución cuantizada orientada a un runtime concreto (Rust sobre macOS Accelerate) con diseño de tensores propio, no de un modelo de propósito general reutilizable en cualquier framework.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline encoder-decoder: torre de texto SigLIP 2 Base (transformer) + decodificador autoregresivo de trazos Penling v3 (PenGPT) |
| Parámetros totales | No disponible de forma desagregada; el repositorio pesa 0,3 GB y la transferencia total de los seis ficheros es de 272.730.478 bytes |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 64 posiciones de tokens de texto para el codificador (entrada fija con padding a derecha); generación de hasta 368 tokens de trazo |
| Tipos de cuantización | INT4 en 73 matrices densas y en las tablas de embedding (grupos de 32 valores en 20 bytes: escala FP16 + mínimo + códigos de 4 bits); resto de pesos en FP16 |
| Idiomas soportados | en, ru, es, fr, de, zh, ja, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout de tensores propio de Dabbed (`v1/siglip2.safetensors`, `conditioning.safetensors`, `penling-v3.safetensors`), `tokenizer.json.gz`, `drawing.json`, `manifest.json` |

## Arquitectura y entrenamiento

La ruta de texto reduce la descripción a minúsculas, la tokeniza sin token de inicio, añade el token de fin y aplica padding a la derecha hasta 64 posiciones; las entradas más largas deben recortarse. El codificador (SigLIP 2 Base, vocabulario de 256.000 entradas) normaliza la proyección de la posición final. Las 200.000 filas centrales del vocabulario se factorizan en 576 componentes principales, mientras que las 56.000 restantes conservan su anchura completa de 768; ambas tablas y 73 matrices densas se almacenan en INT4 con reconstrucción `mínimo + escala × código`.

El acoplamiento entre dominios se resuelve con una proyección de 768 a 1152 dimensiones ajustada mediante regresión ridge centrada sobre 3.142 prompts de calibración en inglés, con 160 prompts de validación. En inferencia, la aplicación combina el vector proyectado con un vector de concepto de Penling (345 pares de conceptos disponibles) cuando la similitud y la ventaja frente al siguiente candidato lo justifican; un concepto aporta como máximo el 85 % antes de la normalización. Penling v3 genera hasta 368 tokens de trazo en modo Quick Draw con guidance 2.0 y temperatura 0.6, y la aplicación expande las fusiones de trazos respetando las elevaciones de lápiz. No se indica en la información disponible que haya habido fases de RLHF o DPO.

## Capacidades

- Conversión de texto a dibujo de líneas vectoriales (trazos) en modo Quick Draw.
- Multilingüe en ocho idiomas: inglés, ruso, español, francés, alemán, chino, japonés y árabe.
- Control de estilo de trazo mediante vocabulario de trazos, fusiones y tokens especiales definidos en `drawing.json`.
- Generación determinista reproducible bajo las mismas semillas y parámetros de muestreo (la decodificación empaquetada reprodujo los tokens de referencia en los 160 prompts de prueba).
- Renderizado posterior a tamaño y color arbitrarios, al trabajar sobre trazos y no sobre píxeles.
- Inferencia local y offline tras la descarga inicial (los prompts y los dibujos no salen del equipo).
- No dispone de tool calling, function calling, capacidades de visión, audio ni modo de razonamiento extenso.

## Casos de uso

- Ilustración rápida en editores de notas: al introducir una descripción breve en un cuadro de texto, la herramienta sustituye la etiqueta por un croquis de líneas y permite deshacer para recuperar el texto, útil para documentación técnica con iconografía generada al vuelo.
- Bocetado en aplicaciones educativas: la ventana de 64 tokens acepta descripciones cortas (objetos, animales, vehículos), suficiente para ejercicios de vocabulario o ilustración en clases con salida vectorial editable.
- Generación de iconos esbozados para prototipos de interfaz: el resultado en trazos es escalable y recoloreable, por lo que encaja en wireframes y maquetas sin depender de servicios en la nube.
- Aplicaciones offline con requisitos de privacidad: al ejecutarse íntegramente en Apple silicon mediante macOS Accelerate y descargarse una revisión fijada, es adecuado para entornos sin conexión donde los prompts no deben salir del dispositivo.
- Apoyo a personas con dificultades de expresión escrita: convierte frases mínimas en una representación visual inmediata, útil en herramientas de comunicación aumentativa.
- Pruebas de concepto de pipelines texto-a-trazo: el paquete sirve como referencia para implementar decodificación de tokens de trazo con pesos cuantizados en INT4 y reescalado por grupos.
- Generación de conjuntos de datos sintéticos de esbozos para entrenar clasificadores o modelos de dibujo, siempre revisando manualmente las salidas por los errores de composición documentados.

## Benchmarks y rendimiento

La evaluación publicada compara el paquete cuantizado con la referencia INT4 usando semilla 42, las mismas entradas de muestreo y 20 prompts en cada uno de los ocho idiomas. Penling Judge E clasificó los bocetos terminados para 12 objetos familiares por idioma:

| Idioma | Reconocidos sobre 12 |
|---|---:|
| Inglés | 12 |
| Ruso | 10 |
| Español | 11 |
| Francés | 11 |
| Alemán | 12 |
| Chino | 11 |
| Japonés | 12 |
| Árabe | 12 |
| Total | 91 / 96 |

Tanto el modelo empaquetado como la referencia INT4 obtuvieron 91 sobre 96. Los sujetos ya están presentes en el índice de conceptos, por lo que la prueba mide un conjunto estrecho de dibujos familiares; las otras 64 descripciones (detalles y sujetos poco conocidos) se valoraron por revisión visual. El decodificador empaquetado reprodujo los tokens de trazo de referencia en los 160 prompts, con SHA-256 del manifiesto `e38bfb8fa4ce76597eeefdb32b7b4ee537074d1632d323138c1b970b9a531037`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible; el paquete pesa 272.730.478 bytes (0,3 GB), por lo que la huella de memoria del decodificador y del codificador cuantizado es pequeña.
- Plataforma objetivo declarada: Apple silicon con macOS utilizando Accelerate para la inferencia en Rust.
- GPU recomendadas: no disponible; el runtime documentado no usa CUDA.
- Compatibilidad con GPU de consumo (RTX 4090 y similares): no disponible; los tensores siguen un layout propio de Dabbed y requieren un decodificador compatible, por lo que no se pueden cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draw-from-Text (cuberone) | No disponible (0,3 GB, pesos INT4/FP16) | 64 tokens de texto; 368 tokens de trazo | Texto a esbozo vectorial, 8 idiomas | Apache 2.0 | Hugging Face, formato propio de Dabbed |
| Penling v3 (`sirish27/penling`) | No disponible | No disponible | Generación de trazos Quick Draw | No disponible en la información | Hugging Face, revisión fijada referenciada |
| SigLIP 2 Base text tower (`Veritone/siglip2-base-patch16-224-text`) | Base (torre de texto de 768 dimensiones, vocabulario de 256.000 entradas) | No disponible | Codificador texto-imagen multilingüe | No disponible en la información | Hugging Face |
| PenGPT (`greydanus/pengpt`) | No disponible | No disponible | Generación autoregresiva de trazos | No disponible en la información | GitHub |

## Limitaciones y advertencias

- Riesgo de errores de composición: en la revisión visual el búho apareció a menudo sin la rama solicitada, la caballito de mar se confundió a veces con un caballo y pueden faltar accesorios o aparecer números incorrectos de partes.
- Las traducciones de los prompts de evaluación se prepararon sin revisión humana de idioma.
- Los dibujos varían con el muestreo; no hay garantía de reproducibilidad entre ejecuciones salvo con semillas y parámetros fijos.
- Longitud de entrada limitada a 64 tokens con padding fijo a la derecha; los prompts más largos deben acortarse.
- La evaluación publicada es estrecha (12 objetos familiares ya presentes en el índice de conceptos) y no cubre benchmarks estándar.
- El formato de pesos es propietario de Dabbed (layout de tensores propio, cuantización INT4 agrupada de 32 valores en 20 bytes y factorización PCA del vocabulario); no es portable sin un decodificador compatible.
- Escasa adopción y validación comunitaria: 0 descargas y 1 like en el momento de la consulta, con publicación el 30 de diciembre de 2026.
- Sesgos: no se documentan sesgos específicos; el sesgo potencial deriva de los datos Quick, Draw! de Google y de los 3.142 prompts de calibración en inglés.
- Licencia Apache 2.0 con fichero NOTICE que detalla revisiones y cambios de código fuente; respetar las atribuciones de Penling v3, PenGPT, SigLIP 2 y Quick, Draw! (CC BY 4.0) en redistribuciones.
- Revisar manualmente el arte generado antes de emplearlo en contextos donde la precisión importe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cuberone/Draw-from-Text
- Ficheros v1: https://huggingface.co/cuberone/Draw-from-Text/tree/main/v1
- Manifiesto: https://huggingface.co/cuberone/Draw-from-Text/blob/main/v1/manifest.json
- Licencia: https://huggingface.co/cuberone/Draw-from-Text/blob/main/LICENSE
- Avisos legales: https://huggingface.co/cuberone/Draw-from-Text/blob/main/NOTICE
- Penling v3 (revisión fijada): https://huggingface.co/sirish27/penling/tree/b928f2224ed9fe8aafef2eb7cbb99e09297cb249
- PenGPT: https://github.com/greydanus/pengpt/tree/2345402e36b941e5a08f12a62cc8ef81cbfb0022
- Veritone SigLIP 2 text tower (revisión fijada): https://huggingface.co/Veritone/siglip2-base-patch16-224-text/tree/244756f723145e0efde10e0aab99248e590f0081
- Quick, Draw! Dataset: https://github.com/googlecreativelab/quickdraw-dataset
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
