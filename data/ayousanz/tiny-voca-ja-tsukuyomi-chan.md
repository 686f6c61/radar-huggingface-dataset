# ayousanz/tiny-voca-ja-tsukuyomi-chan

## Resumen

Tiny Voca Japanese — Tsukuyomi-chan es un modelo de síntesis de voz (text-to-speech) en japonés de tamaño muy reducido, desarrollado por el usuario ayousanz a partir del modelo base n4ze3m/tiny-voca. Con 4,59 millones de parámetros y una salida de audio mono a 24 kHz, está diseñado para ejecutarse íntegramente en CPU, sin necesidad de GPU ni de claves de API, lo que lo hace adecuado para aplicaciones locales y de bajo consumo de recursos.

El modelo adapta la arquitectura original de Tiny Voca al japonés mediante un front-end de procesamiento lingüístico basado en pyopenjtalk-plus, que extrae fonemas, acento y límites de frase. La voz sintetizada corresponde al personaje de material libre Tsukuyomi-chan (CV. Yumesaki Rei), y el modelo se distribuye con las condiciones de uso derivadas del corpus de dicho personaje, no como un modelo genérico de TTS.

Es relevante ahora porque demuestra que es viable obtener TTS japonés inteligible con un presupuesto de parámetros y memoria muy bajo: el paquete PyTorch ocupa 18,42 MB y el conjunto ONNX 21,88 MB, con un consumo de memoria residente de aproximadamente 483 MiB en PyTorch y 322 MiB en ONNX. Esto lo sitúa en el terreno de la inferencia en dispositivos modestos y en entornos sin acelerador dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Voca (no se detalla la topología interna en la información disponible) |
| Parametros totales | 4,59 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS; procesa texto de entrada por frases) |
| Tipos de cuantizacion | no disponible; se ofrecen pesos PyTorch y un conjunto ONNX |
| Idiomas soportados | japonés (ja) |
| Licencia | other, con nombre tsukuyomi-chan-corpus (condiciones derivadas del corpus de Tsukuyomi-chan) |
| Formato de pesos | PyTorch (18,42 MB) y ONNX (conjunto de 21,88 MB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Front-end lingüístico | pyopenjtalk-plus (fonemas, acento, límites de frase) |
| Modelo base | n4ze3m/tiny-voca (Apache-2.0) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red más allá de su pertenencia a la familia Tiny Voca, un diseño de TTS compacto orientado a CPU. El modelo base n4ze3m/tiny-voca es de código abierto bajo Apache-2.0, y esta variante japonesa reutiliza esa arquitectura incorporando un front-end específico para japonés: pyopenjtalk-plus se encarga de la conversión de texto a fonemas, la asignación de acento y la segmentación en límites de frase, que alimentan al sintetizador.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El dato conocido es que la voz se entrena sobre el corpus de Tsukuyomi-chan (CV. Yumesaki Rei), un material de voz libre publicado por el personaje. La adaptación al japonés y los detalles técnicos se documentan en la rama research/japanese-tts del repositorio de GitHub del autor.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida mono a 24 kHz.
- Procesamiento lingüístico japonés mediante pyopenjtalk-plus: fonemas, acento y límites de frase.
- Inferencia en CPU sin GPU ni claves de API.
- Dos rutas de ejecución: PyTorch y ONNX.
- Demo local con interfaz web en http://127.0.0.1:7860 para generar, reproducir y guardar audio en WAV.
- No se documentan capacidades de clonación de voz, multilingüismo, control emocional ni tool calling, por lo que se consideran no disponibles.

## Casos de uso

- Lectura de textos en aplicaciones locales: el modelo sintetiza japonés en CPU con un consumo de memoria de 322-483 MiB, por lo que puede integrarse en aplicaciones de escritorio que lean artículos o documentos sin depender de servicios en la nube.
- Asistentes de voz sin conexión: al no requerir API ni GPU, encaja en asistentes embebidos o de escritorio que deban funcionar en redes aisladas o con requisitos de privacidad estrictos.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos japoneses, con latencia RTF de 0,0208 en PyTorch sobre Ryzen 9 5900X a 4 hilos, lo que permite generar audio más rápido que tiempo real.
- Prototipado de videojuegos y narrativa interactiva: el tamaño reducido (18,42 MB en PyTorch) permite empaquetar el modelo junto con el juego y generar diálogos de personaje con la voz de Tsukuyomi-chan.
- Generación de avisos y locuciones automatizadas: integración en scripts que produzcan anuncios breves en japonés para sistemas de megafonía o aplicaciones de domótica, aprovechando la ruta ONNX para despliegues ligeros.
- Investigación en TTS de bajo coste: sirve como referencia reproducible para estudiar adaptaciones de modelos compactos a nuevos idiomas y para comparar el rendimiento CPU de PyTorch frente a ONNX con las métricas RTF y RSS publicadas.

## Benchmarks y rendimiento

| Métrica | PyTorch | ONNX |
|---|---|---|
| RTF (tiempo de generación / duración del audio) | 0,0208 | 0,0341 |
| Memoria residente (RSS) | ~483 MiB | ~322 MiB |
| Tamaño de los artefactos | 18,42 MB | 21,88 MB |

Medición sobre Ryzen 9 5900X con 4 hilos y 50 frases en modo warm, sin incluir la carga inicial. No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El consumo de memoria del sistema es de aproximadamente 483 MiB en PyTorch y 322 MiB en ONNX.
- GPU recomendadas: no disponibles ni necesarias; no se documenta soporte de aceleración por GPU.
- Cabe en cualquier equipo de consumo: el requisito es CPU con al menos 4 hilos para las cifras de RTF publicadas, además de Python 3.11 o superior, Git y uv.
- Opciones de despliegue: ejecución local mediante el repositorio tiny-voca (rama research/japanese-tts) con el extra japanese y el grupo demo; ruta ONNX para integraciones más ligeras. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de TTS.
- Latencia y throughput: RTF de 0,0208 en PyTorch y 0,0341 en ONNX sobre Ryzen 9 5900X a 4 hilos, lo que equivale a generar audio entre aproximadamente 29 y 48 veces más rápido que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Voca Japanese — Tsukuyomi-chan | 4,59 M | Japonés | CPU (PyTorch/ONNX) | tsukuyomi-chan-corpus | Hugging Face y GitHub |
| n4ze3m/tiny-voca (base) | no disponible en la información | Inglés | CPU | Apache-2.0 | Hugging Face y GitHub |
| Otros sistemas TTS japoneses (p. ej. estilos de la familia VOICEVOX o Piper) | no disponible | Japonés | CPU/GPU | variables | no disponible |

La información proporcionada solo permite comparar con el modelo base, del que se conoce la licencia Apache-2.0 y su orientación a inglés. No se dispone de datos de rendimiento de alternativas comparables en esta misma franja de tamaño, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- La licencia no es estándar: se aplican las condiciones del corpus de Tsukuyomi-chan, con restricciones específicas sobre el uso del audio generado.
- Queda prohibido usar la salida para criticar o atacar a personas, para convocar apoyo o rechazo a posiciones políticas, religiosas o ideológicas concretas, o para publicar contenido de fuerte impacto sin zonificación.
- No se permite redistribuir la salida de forma que terceros puedan reutilizarla, incluida la distribución o venta del audio como material y la creación de nuevos sistemas de síntesis con la voz de Tsukuyomi-chan.
- Cualquier modificación o redistribución del modelo debe mantener la aplicación de las condiciones oficiales a las partes derivadas de Tsukuyomi-chan y obligar a los usuarios a conservar los avisos y condiciones.
- El uso del diseño de personaje y las marcas se rige por la licencia de personaje, separada de la del modelo.
- Solo soporta japonés; no hay soporte multilingüe documentado.
- No se documentan evaluaciones de sesgos, robustez ante texto ambiguo ni tasas de alucinación o errores de pronunciación, por lo que la calidad en producción debe validarse con el dominio concreto.
- Es un modelo no oficial del personaje; no está respaldado por los titulares de Tsukuyomi-chan.
- El rendimiento publicado corresponde a un hardware concreto (Ryzen 9 5900X, 4 hilos); en CPUs más modestas el RTF será previsiblemente mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayousanz/tiny-voca-ja-tsukuyomi-chan
- Repositorio de la adaptación japonesa: https://github.com/ayutaz/tiny-voca/tree/research/japanese-tts
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio del modelo base: https://github.com/n4ze3m/tiny-voca
- Corpus de Tsukuyomi-chan: https://tyc.rei-yumesaki.net/material/corpus/
- Condiciones de uso del corpus: https://tyc.rei-yumesaki.net/material/corpus/#terms3
- Términos del personaje: https://tyc.rei-yumesaki.net/about/terms/
- Condición específica de uso: https://tyc.rei-yumesaki.net/about/terms/#condition3
- uv (gestor de entornos): https://docs.astral.sh/uv/
- Git: https://git-scm.com/
