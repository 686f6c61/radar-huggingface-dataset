# cyberali32112/tiny-ava

## Resumen

tiny-ava es una familia de modelos de síntesis de voz (text-to-speech) de tamano muy reducido, desarrollada por el autor independiente cyberali32112 (mehdi-hf) sobre la arquitectura tiny-voca. Su objetivo es ofrecer síntesis de voz bilingüe persa (farsi) e inglés que funcione íntegramente en CPU, sin conexión y en dispositivos de gama baja como navegadores o terminales Android. La versión v2 tiene 8,2 millones de parámetros y un export ONNX de 34,4 MB, lo que la sitúa entre los modelos TTS más ligeros disponibles para estas dos lenguas.

La relevancia del modelo reside en su eficiencia: según la model card, alcanza 34,1 veces el tiempo real con un solo hilo de CPU y 81,2 veces con cuatro hilos, incluyendo el generador de forma de onda source-filter integrado. Esto lo hace apto para lectores de pantalla offline, aplicaciones de accesibilidad y sistemas embebidos donde no es viable ejecutar un TTS neuronal de mayor tamano. La v2 incorpora tres voces (Parisa y Mana en persa, Maya en inglés) y soporte de code-switching entre ambos idiomas.

El modelo se distribuye bajo licencia CC BY 4.0, con pesos en PyTorch (float32) y ONNX (opset 17), y va acompanado de frontends G2P específicos para persa publicados por el mismo autor. No se trata de un modelo de lenguaje general, sino de un componente TTS especializado, por lo que sus capacidades se limitan a la conversión de texto a audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (TTS neuronal con generador de forma de onda source-filter integrado) |
| Parametros totales | 8,20 M (v2); 4,53 M (v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por fonemas, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos float32 en PyTorch y ONNX) |
| Idiomas soportados | Persa (fa) e inglés (en), con code-switching |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17, float32) |

## Arquitectura y entrenamiento

tiny-ava se construye sobre la arquitectura tiny-voca, un diseno TTS ligero que integra un generador de forma de onda source-filter en el propio modelo, de modo que no requiere un vocoder neuronal externo. La entrada es una secuencia de fonemas IPA unificada de 84 símbolos (compartida entre persa e inglés) con marcas de acento léxico y ezafe persa, y la salida es audio a 24 kHz. El modelo acepta además parámetros de control de velocidad, desplazamiento de tono y rango de tono.

Según la model card, la v2 se entrenó durante aproximadamente 140 000 pasos (curvas de entrenamiento publicadas en `charts/training_curves_v2.png`). La voz Mana se basa en datos de estudio humano reales (Mana-TTS HIGH, CC0), la voz Parisa en el conjunto Chatterbox Run C (incluyendo 1494 fonemas `ژ`) y la voz Maya en el corpus de tiny-voca (CC BY 4.0). No se detalla en la información disponible la composición completa del dataset, el número total de tokens de audio ni si se emplearon técnicas de RLHF o DPO (poco habituales en TTS). La innovación principal es la compacidad extrema combinada con inferencia en CPU a velocidad superior al tiempo real.

## Capacidades

- Síntesis de voz en persa (farsi) e inglés a partir de texto fonetizado (IPA).
- Code-switching dentro de una misma frase entre persa e inglés.
- Tres voces: Parisa (persa, femenina), Mana (persa, femenina, basada en estudio humano real) y Maya (inglés, femenina), seleccionables por ID.
- Control de velocidad de habla, desplazamiento de tono y rango de tono mediante parámetros de entrada.
- Manejo explícito de acento léxico y de ezafe persa a través del tensor `stress`.
- Inferencia 100 % offline en CPU, en navegador o en Android.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo TTS, no un LLM.
- No dispone de visión, audio de entrada ni modo thinking.

## Casos de uso

- Lectores de pantalla offline en Android: el modelo puede integrarse en una app TalkBack (el autor publica una de ejemplo) para leer notificaciones e interfaz en persa e inglés sin conexión, gracias a su velocidad de 34-81 veces el tiempo real en CPU.
- Accesibilidad en navegador: con el export ONNX de 34,4 MB se puede ejecutar TTS directamente en el cliente mediante WebAssembly/ONNX Runtime, sin enviar texto a un servidor y preservando la privacidad.
- Sistemas embebidos y dispositivos de gama baja: al caber en decenas de megabytes y no requerir GPU, es adecuado para Raspberry Pi, routers o terminales con recursos limitados.
- Aplicaciones de aprendizaje de idiomas: las voces persa e inglesa permiten generar pronunciaciones de ejemplo y practicar la distinción de fonemas como `ژ`, con control de velocidad para repetición.
- Audiolibros y contenido educativo en persa: la voz Mana, entrenada con estudio humano real, ofrece una calidad adecuada para narración de textos largos generada por lotes en servidor sin GPU.
- Anuncios y avisos en aplicaciones bilingües: el code-switching permite leer cadenas que mezclan términos ingleses (nombres de producto, siglas) dentro de frases persas sin cambiar de voz.
- Prototipado rápido de interfaces de voz: el formato ONNX y la API de parámetros (velocidad, tono, voz) facilitan integrar TTS en demos y pruebas de usabilidad sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card para tiny-ava v2 sobre clips de test reservados, evaluados con `faster-whisper large-v3`:

| Voz | Idioma | Fuente de datos | CER v2 | CER referencia | WER v2 | WER referencia |
|---|---|---|---:|---:|---:|---:|
| mana (id 2) | Persa | Estudio humano real (Mana-TTS HIGH, CC0) | 5,79 % | 8,13 % | 32,28 % | 40,94 % |
| parisa (id 0) | Persa | Chatterbox Run C (incl. 1494 fonemas `ژ`) | 7,48 % | 9,33 % | 40,14 % | 44,66 % |
| maya (id 3) | Inglés | n4ze3m/tiny-voca (CC BY 4.0) | 2,78 % | 1,72 % | 10,58 % | 7,94 % |

Velocidad de inferencia en CPU (según la model card): 34,1 veces el tiempo real con 1 hilo y 81,2 veces con 4 hilos para la v2; 41,9 y 83,3 veces respectivamente para la v1.

## Requisitos de hardware

- VRAM: no aplica; el modelo está disenado para CPU y no requiere GPU.
- Memoria RAM: el export ONNX ocupa 34,4 MB y los pesos PyTorch 31,3 MB, por lo que cabe holgadamente en cualquier dispositivo con unas pocas decenas de megabytes libres.
- GPU recomendadas: no disponibles ni necesarias; el modelo no está optimizado para GPU.
- CPU: funciona con un solo hilo (34,1 veces el tiempo real); con cuatro hilos alcanza 81,2 veces el tiempo real.
- Cabe en cualquier dispositivo de consumo, incluidos móviles Android y navegadores.
- Opciones de despliegue: ONNX Runtime (navegador o Android), PyTorch para inferencia en servidor; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un TTS de este tipo).
- Latencia y throughput: derivados de la velocidad indicada; para un clip de 10 segundos de audio, la síntesis tardaría aproximadamente 0,29 s con 1 hilo y 0,12 s con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-ava v2 | 8,20 M | Persa, inglés | no disponible | CER 5,79-7,48 % (fa), 2,78 % (en) | CC BY 4.0 | Hugging Face, ONNX, PyTorch |
| tiny-ava v1 | 4,53 M | Persa | no disponible | no disponible en la información | CC BY 4.0 | Hugging Face |
| tiny-voca | no disponible | Inglés | no disponible | CER 1,72 % (referencia en inglés) | CC BY 4.0 | Hugging Face / GitHub |
| Modelos TTS neuronales convencionales (p. ej. VITS, XTTS) | decenas a cientos de M | múltiples | no aplica | no disponible | variables | requieren GPU o CPU potente |

La comparación con modelos TTS de mayor tamano no puede cuantificarse con los datos disponibles; la ventaja diferencial de tiny-ava es su tamano (8,2 M) y su velocidad en CPU, a costa de una calidad inferior en inglés frente a su referencia (CER 2,78 % frente a 1,72 %).

## Limitaciones y advertencias

- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El inglés obtiene peores resultados que su referencia (CER 2,78 % frente a 1,72 %; WER 10,58 % frente a 7,94 %), por lo que la calidad en inglés es inferior a la del corpus original tiny-voca.
- El WER en persa es elevado (32-40 %), lo que sugiere errores de pronunciación o inteligibilidad en frases complejas pese al CER bajo.
- Requiere un frontend G2P externo para convertir texto a fonemas IPA; el modelo no acepta texto sin procesar. Los frontends publicados son `mehdi-hf/persian-g2p-tiny` (MIT) y `mehdi-hf/persian-g2p-0.6b` (Apache-2.0).
- Solo hay tres voces y dos idiomas; no cubre otros idiomas ni voces masculinas.
- La velocidad neuronal debe limitarse a aproximadamente 1,3; para 1,5-3,5 veces se recomienda Sonic WSOLA, lo que puede degradar la calidad.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y mantener el aviso de licencia.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí de pronunciaciones incorrectas o artefactos acústicos en textos fuera de dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-10) es posterior a la actual, lo que sugiere metadatos inconsistentes; conviene verificar la integridad de los archivos con los SHA256 publicados.
- No se han publicado datos sobre sesgos demográficos o acentuales de las voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberali32112/tiny-ava
- Demo en Spaces: https://huggingface.co/spaces/mehdi-hf/tiny-ava-demo
- Repositorio GitHub (app Android y código): https://github.com/mallahyari/tiny-ava
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Frontend G2P persa ligero: https://huggingface.co/mehdi-hf/persian-g2p-tiny
- Frontend G2P persa 0.6B: https://huggingface.co/mehdi-hf/persian-g2p-0.6b
