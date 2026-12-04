# LifeAi-dev/BlueV3-onnx

## Resumen

BlueV3-onnx es un paquete de inferencia en formato ONNX Runtime del modelo de síntesis de voz BlueV3, desarrollado por LifeAi-dev a partir de los pesos PyTorch de notmax123. Se trata de un sistema de text-to-speech multilingüe zero-shot que genera audio a 44,1 kHz combinando un modelo flow-matching de texto a latente, un predictor de duración y un autoencoder de audio. La identidad de la voz se define mediante un clip de referencia, cuyos tokens de estilo se almacenan en un fichero JSON.

El modelo cubre siete idiomas entrenados (hebreo, inglés, alemán, español, italiano, ruso y yiddish) y emplea frontales G2P específicos: RenikudPlus para hebreo y polyg2p para el resto, con variante castellana por defecto en español. Esta release (`v3.0.1`, checkpoint `702000`) incorpora 500 iteraciones adicionales de RL con FlowTTS-GRPO orientadas a mejorar las pausas, un nuevo modelo de duración con ritmo calibrado para hebreo y un ajuste de velocidad calibrado (`speed=1.0` equivale a ritmo de lectura natural).

Es relevante porque ofrece TTS multilingüe zero-shot de alta fidelidad en un paquete ONNX autocontenido (3,5 GB) que no requiere PyTorch para inferencia ni para crear nuevas voces, con licencia MIT y un motor de referencia abierto (BlueTTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching texto-a-latente + predictor de duración + autoencoder de audio (decoder estilo Supertonic-3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunks de hasta 300 tokens fonémicos; ventana de referencia de 129 frames latentes, ~9,0 s) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | he, en, de, es, it, ru, yi |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/`), más codec en safetensors (`model.safetensors` del repo `blue-codec`) |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques: un modelo flow-matching de texto a latente (entrenado desde cero sobre el nuevo espacio latente del autoencoder, con EMA a 700k pasos), un predictor de duración y un autoencoder de audio entrenado desde cero con decoder estilo Supertonic-3 (EMA 380k). El text-to-latent incorpora etiquetas de idioma, relleno de bordes en entrenamiento y referencias del mismo hablante de 3-10 s con la corrección Robust Speech Flow (forma L1). La identidad de voz se extrae de los primeros 129 frames latentes (~9,0 s) para condicionar la voz y los primeros 144 para el predictor de duración.

Sobre el checkpoint EMA de 700k se aplicaron 1.500 iteraciones de FlowTTS-GRPO (arXiv 2606.23190) con recompensas de similitud de hablante, 1 - WER/PER y DNSMOS OVRL (pesos 1/1/0,4), aumentación de casos difíciles (repeticiones de palabra y frase) y rollouts SDE aleatorios de 5-8 pasos, sobre prompts en hebreo, inglés, alemán, español, italiano y ruso. Esta release añade 500 iteraciones más con una recompensa que desplaza la proporción de pausas hacia el habla leída. El frontal G2P migró de eSpeak a polyg2p (Apache-2.0) para en, de, es e it, y a RenikudPlus 0.5.0 para hebreo.

## Capacidades

- Síntesis de voz multilingüe zero-shot en siete idiomas (he, en, de, es, it, ru, yi) a partir de texto plano.
- Clonación de voz mediante clip de referencia: la identidad se captura en un JSON de voz con tokens de estilo; se pueden crear voces nuevas con `onnx/reference_encoder.onnx` sin PyTorch.
- Quince voces preentrenadas incluidas (`maya`, `noa`, `lily`, `adam`, `daniel`, `tamar`, `shira`, `yael`, `emma`, `sara`, `david`, `jonathan`, `ethan`, `michael`, `ariel`), con voces femeninas y masculinas.
- Control de velocidad calibrado por voz e idioma (`speed_scale` en cada JSON de voz); `speed=1.0` corresponde a ritmo de lectura natural.
- Normalización de texto hebreo (números, fechas, moneda, acrónimos, URLs) y manejo de texto puntiagudo (se eliminan los puntos antes de la inferencia).
- Variante de español latinoamericano (`BLUE_ES_VARIANT=es-419`) además del castellano por defecto.
- Salida de audio a 44,1 kHz mono con limitador de picos suave (0,95) en todas las rutas de salida.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración: el modelo permite generar voz natural a 44,1 kHz con pausas calibradas hacia el habla leída, adecuado para textos largos troceados en chunks de hasta 300 tokens fonémicos.
- Doblaje y localización multilingüe: con siete idiomas entrenados y clonación zero-shot, se puede mantener una identidad de voz consistente entre versiones en hebreo, inglés, español o ruso.
- Asistentes de voz en hebreo: el frontal RenikudPlus con normalización de números, fechas y acrónimos facilita la lectura correcta de texto real en aplicaciones de accesibilidad.
- Contenido educativo y e-learning: el control de velocidad calibrado por voz permite ajustar el ritmo de locución sin distorsionar la prosodia de referencia.
- Prototipado rápido en navegador: la demo en bluetts.com y el paquete ONNX permiten evaluar voces antes de integrar el modelo en un producto.
- Integración en aplicaciones de escritorio o servidor sin PyTorch: al ser ONNX Runtime, se puede desplegar en entornos donde no se dispone de stack PyTorch, incluyendo la creación de voces nuevas con el encoder de referencia.
- Generación de voces personalizadas: a partir de una grabación de referencia de 3-10 s se puede construir un JSON de voz válido para esta release y usarlo en producción.

## Benchmarks y rendimiento

La model card menciona una tabla de puntuaciones sobre un conjunto de test no visto (200 frases en hebreo y 100 en inglés, voces nunca vistas en entrenamiento, 8 pasos, CFG 4, semilla 11), comparando `701500` (v3.0.0) con `702000` (esta release) y marcando diferencias como mejor o peor. Sin embargo, los valores numéricos de esa tabla no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 3,5 GB en disco, lo que da una cota inferior orientativa para pesos en memoria.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del paquete sugiere que podría caber en GPUs con 8-12 GB, pero no hay dato oficial.
- Opciones de despliegue: ONNX Runtime mediante el motor BlueTTS (`blue_onnx`), con el parche `bluetts/blue-release.patch` hasta que se fusione upstream; se requiere onnxruntime 1.27-1.29 para salida idéntica en yiddish.
- Latencia y throughput: no disponibles; se documenta el punto de operación (8 pasos Euler, CFG 4, cond y uncond en una sola llamada al campo vectorial por paso, chunks de hasta 300 tokens fonémicos con 0,1 s de silencio entre chunks).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (TTS multilingüe zero-shot). Se indica "no disponible".

## Limitaciones y advertencias

- El francés no es un idioma entrenado; no debe esperarse calidad en esa lengua.
- Los JSON de voz son válidos solo para esta release; las voces de Blue 2.6 y checkpoints anteriores no son compatibles.
- Un frontal que elimine las etiquetas de idioma (`<lang>` ... `</lang>`) produce duraciones incorrectas (medido: 9,75 s en lugar de 3,62 s para una frase); es obligatorio usar el `blue_onnx` parcheado.
- El ajuste de velocidad calibrado requiere BlueTTS `main` desde 2026-11-15; código anterior ignora `speed_scale` y reproduce a ritmo no calibrado.
- Los léxicos de alemán e italiano derivan de Wiktionary (CC BY-SA); `BLUE_G2P_NOLEX=1` cambia a reglas de polyg2p con menor acuerdo con las etiquetas de entrenamiento.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales de licencia más allá de MIT; el uso comercial está permitido por la licencia, pero conviene verificar las licencias de los datos G2P de terceros.
- El repo no registra descargas ni likes y fue creado recientemente; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LifeAi-dev/BlueV3-onnx
- Pesos PyTorch: https://huggingface.co/notmax123/BlueV3
- Codec de audio: https://huggingface.co/notmax123/blue-codec
- Código BlueTTS: https://github.com/maxmelichov/BlueTTS
- Demo en navegador: https://bluetts.com
- Paper FlowTTS-GRPO: arXiv 2606.23190 (referenciado en la model card)
