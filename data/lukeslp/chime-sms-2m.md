# lukeslp/chime-sms-2m

## Resumen

Chime-SMS-2M es un modelo de lenguaje a nivel de palabra desarrollado por Luke Steuber para su teclado Android LocalType. Con 2.025.114 parámetros, su función no es la generación de texto libre sino el ranking de candidatos en la franja de sugerencias de un teclado: predecir la siguiente palabra tras un espacio o completar la palabra que se está escribiendo. Se distribuye empaquetado como un fichero int8 de 2,2 MB que se ejecuta en el propio dispositivo con solo NumPy, sin dependencias de runtime de deep learning.

La arquitectura sigue el diseño CIFG-LSTM publicado para el modelo de predicción de Gboard en 2018 (Hard et al.): una única capa recurrente de 670 unidades proyectada a 96 dimensiones, con embeddings de entrada y salida atados. El vocabulario es de 16.384 tokens (16.054 palabras, 293 emoji, 31 signos de puntuación y 6 tokens especiales) y el contexto de entrada es la frase en curso, hasta 63 tokens.

Es relevante como referencia de eficiencia extrema en el borde: 161,6 millones de palabras de entrenamiento, 2 horas y 2 minutos de entrenamiento en una sola A100 y una latencia p95 en caliente de 3,09–3,24 ms medida en dos Pixel. La versión descrita en esta ficha es Chime 1.1 (octubre de 2026); existe un retrain posterior, Chime 1.2, publicado como modelo separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CIFG-LSTM de una capa (670 unidades, proyeccion a 96 dimensiones), embeddings de entrada y salida atados |
| Parametros totales | 2.025.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 63 tokens (la frase en curso) |
| Tipos de cuantizacion | int8 (fichero `cifg_int8.bin`, 2,22 MB); pesos float32 en `model.safetensors` |
| Idiomas soportados | ingles |
| Licencia | CC BY-SA 4.0 para los pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors (float32) y binario int8 propietario con vocabulario embebido |

| Parametro adicional | Valor |
|---|---|
| Vocabulario | 16.384 tokens (16.054 palabras, 293 emoji, 31 signos de puntuacion, 6 especiales) |
| Libreria de inferencia | NumPy (sin framework de deep learning) |
| Tamano del repo | 0,0 GB |
| Dataset de entrenamiento | allenai/soda, OpenAssistant/oasst2, taskmaster1, taskmaster3 |
| Descargas / likes | 118 / 2 |

## Arquitectura y entrenamiento

El modelo es una LSTM con compuertas de entrada acopladas (CIFG, *coupled input-forget gate*), una variante que fusiona las compuertas de entrada y olvido en una sola para reducir el coste de cómputo manteniendo la capacidad expresiva. Consta de una única capa recurrente de 670 unidades cuya salida se proyecta a 96 dimensiones; los embeddings de entrada y de salida comparten matriz, lo que reduce el recuento de parámetros de forma significativa en un modelo de este tamaño. El vocabulario de 16.384 entradas está dominado por palabras, con un conjunto pequeño de emoji y signos de puntuación, lo que refleja el dominio objetivo: mensajería SMS y escritura en teclado móvil.

El entrenamiento consumió 161,6 millones de palabras y se completó en 2 horas y 2 minutos en una sola A100. Los datos provienen de cuatro corpus conversacionales e instruccionales: SODA (diálogos sociales derivados de narrativas), OpenAssistant/oasst2 (conversaciones multirrorno), y Taskmaster 1 y 3 (diálogos orientados a tareas). No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación; el modelo está optimizado para la predicción de la siguiente palabra, no para seguir instrucciones. La innovación principal no es algorítmica sino de despliegue: cuantización a int8 hasta 2,22 MB y una implementación de inferencia en NumPy puro que corre offline en el dispositivo.

## Capacidades

- Predicción de la siguiente palabra tras un espacio en la frase en curso.
- Completado de la palabra parcialmente escrita cuando no hay espacio final.
- Ranking de hasta *k* candidatos (por defecto 6) para la franja de sugerencias.
- Manejo de vocabulario conversacional cotidiano y emoji, orientado a mensajería.
- Inferencia offline en dispositivo con solo NumPy, sin GPU ni runtime de DL.
- Ejecución en tiempo real por pulsación de tecla (p95 en caliente de 3,09–3,24 ms en Pixel).
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- No corrige ortografía: esa función reside en la capa de aplicación, no en el modelo.
- Multilingüe: solo inglés.

## Casos de uso

- **Teclado Android con predicción en dispositivo**: integrado en LocalType, el modelo se ejecuta en cada pulsación para poblar la franja de sugerencias; su tamaño int8 de 2,22 MB y su latencia sub-4 ms lo hacen viable sin conexión y sin consumo apreciable de batería.
- **Autocompletado de SMS y mensajería corta**: dado el vocabulario centrado en palabras y emoji y el contexto de hasta 63 tokens, es adecuado para frases de conversación cotidiana donde la siguiente palabra es predecible por contexto local.
- **Aplicaciones de escritura sin conectividad**: al requerir solo NumPy y ejecutarse offline, encaja en entornos con requisitos de privacidad estrictos donde el texto no puede salir del dispositivo (sanidad, legal, administración pública).
- **Prototipado de interfaces de entrada en investigación**: sirve como línea base reproducible de un modelo de lenguaje a nivel de palabra de ~2 M de parámetros para experimentos de HCI sobre aceptación de sugerencias y coste cognitivo.
- **Dispositivos de recursos muy limitados**: con 2,22 MB en int8 y sin dependencias de framework, es desplegable en hardware embebido o navegador (el autor ofrece una demo web) donde un transformer no cabría.
- **Evaluación comparativa de teclados**: el modelo y su benchmark asociado permiten reproducir experimentos de corrección y completado frente a Gboard en condiciones controladas de dispersión de pulsaciones.
- **Sistemas de sugerencia con personalización en la capa de aplicación**: los pesos permanecen fijos y la adaptación al usuario se gestiona fuera del modelo (LocalType aprende elecciones de palabras por separado), lo que simplifica el versionado y la actualización del artefacto.

## Benchmarks y rendimiento

El autor publica un benchmark de comparación de teclados (11 de octubre de 2026) que mide el texto final depositado en un editor, no la precisión del modelo aislado. LocalType 0.5.14 con Chime activo frente a Gboard 18.4.1.985164140 en Pixel 9a y Pixel 10, con 100 frases inventadas, 200 erratas plantadas y toques simulados a 60 ms:

| Condición (200 erratas plantadas) | LocalType corregidas / erróneas | Gboard corregidas / erróneas | Diferencia, IC 95 % |
|---|---|---|---|
| Dispersión 14 px, nativo | 134 / 15 | 103 / 10 | +0,155 [+0,10, +0,215] |
| Dispersión 23,5 px, nativo | 127 / 15 | 106 / 21 | +0,105 [+0,045, +0,165] |
| Dispersión 33 px, nativo | 110 / 26 | 100 / 38 | +0,05 [−0,01, +0,11] |
| Dispersión 23,5 px, web | 125 / 15 | 106 / 21 | +0,095 [+0,035, +0,155] |

A 33 px la diferencia no se separa de cero. LocalType no modificó ninguna palabra correcta salvo a 33 px (4 de 200 frente a 5 de Gboard). Trece de las 200 erratas plantadas son a su vez palabras y ninguno de los dos teclados las corrige. El autor retira explícitamente una cifra anterior de esta model card (133 frente a 2 con toques en el centro exacto de la tecla) por considerarla un artefacto del comportamiento de Gboard ante toques perfectamente centrados.

No se han publicado resultados de benchmarks de lenguaje estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está diseñado para esas tareas.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo no requiere GPU para inferencia. El fichero int8 ocupa 2,22 MB y los pesos float32 en safetensors son igualmente mínimos.
- **CPU**: cualquier ARM64 o x86 moderna; la inferencia usa solo NumPy.
- **GPU recomendadas**: ninguna para despliegue. Para reentrenamiento, el autor reporta 2 h 2 min en una sola A100.
- **Consumer GPU**: irrelevante para inferencia; cabe en cualquier dispositivo, incluido un teléfono de gama media.
- **Opciones de despliegue**: script `inference.py` con NumPy (`LocalTypeModel().predict("see you ", k=6)`), fichero `cifg_int8.bin` leído por `read_bin`, y demo web en el navegador. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- **Latencia**: p95 en caliente de 3,09–3,24 ms en dos Pixel; el benchmark de teclado usó toques simulados a 60 ms.
- **Throughput**: no disponible.

## Comparativa con modelos similares

La comparación relevante es con los modelos de predicción de siguiente palabra publicados para teclados, no con LLM generativos:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chime-SMS-2M (2026) | 2,03 M | 63 tokens | CC BY-SA 4.0 (pesos), Apache-2.0 (código) | Hugging Face, int8 2,22 MB |
| Gboard next-word (Hard et al., 2018) | 1,4 M | no disponible | no disponible (propietario) | no disponible |
| Next-word models (Xu et al., 2023) | 2,4–4,4 M | no disponible | no disponible (propietario) | no disponible |
| Chime 1.2 (retrain nov. 2026) | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face (`lukeslp/chime`) |

El autor advierte que estas cifras comparan tamaños de modelos publicados, no modelos instalados actualmente ni precisión de predicción. Los modelos de Gboard son propietarios y no están disponibles para descarga, por lo que la comparación es solo de orden de magnitud.

## Limitaciones y advertencias

- **No es un modelo generativo de propósito general**: no sigue instrucciones, no mantiene conversaciones y no debe usarse como chatbot ni para generación de texto libre.
- **No corrige ortografía**: la corrección de erratas es responsabilidad de la capa de aplicación; el modelo solo rankea candidatos.
- **Contexto muy corto**: 63 tokens, limitado a la frase en curso; no hay memoria de conversación más allá de esa ventana.
- **Solo inglés**: no hay soporte multilingüe documentado.
- **Riesgo de alucinación léxica**: al ser un modelo estadístico de palabra, puede sugerir palabras gramaticalmente plausibles pero semánticamente inadecuadas; el ranking de candidatos mitiga el impacto porque el usuario elige.
- **Sesgos**: no se documenta ninguna evaluación de sesgos en la información disponible; los corpus de entrenamiento (SODA, oasst2, Taskmaster) pueden introducir sesgos conversacionales y de registro.
- **Licencia CC BY-SA 4.0 en los pesos**: impone atribución y *share-alike*; conviene revisar la compatibilidad con productos comerciales cerrados antes de redistribuir pesos modificados. El código es Apache-2.0.
- **Versión obsoleta en producción**: esta ficha describe Chime 1.1; el autor recomienda Chime 1.2 para nuevos despliegues, y la demo web ya ejecuta la versión nueva.
- **Benchmark con alcance limitado**: el benchmark de teclado mide texto depositado en un editor con toques simulados, no la precisión del modelo aislado, y a 33 px de dispersión la ventaja frente a Gboard no es estadísticamente distinguible de cero.
- **Formato de pesos propietario**: el fichero int8 `cifg_int8.bin` requiere el lector `read_bin` del repositorio; no es un formato estándar de la industria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukeslp/chime-sms-2m
- Chime 1.2 (retrain de noviembre de 2026): https://huggingface.co/lukeslp/chime
- Demo en navegador: https://dr.eamer.dev/chime/
- Writeup y tarjetas de mediciones: https://dr.eamer.dev/chime/writeup.html
- Aplicación LocalType (teclado Android): https://dr.eamer.dev/downloads/apps/localtype/
- Hard et al., 2018, arquitectura CIFG de Gboard: https://arxiv.org/abs/1811.03604
- Xu et al., 2023, modelos next-word de 2,4–4,4 M: https://arxiv.org/abs/2305.18465
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Taskmaster 1: https://huggingface.co/datasets/google-research-datasets/taskmaster1
- Dataset Taskmaster 3: https://huggingface.co/datasets/google-research-datasets/taskmaster3
