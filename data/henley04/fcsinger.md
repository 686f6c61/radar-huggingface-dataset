# Henley04/FCSinger

## Resumen

FCSinger es un modelo de sintesis de voz cantada (singing voice synthesis) desarrollado por el usuario Henley04 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un sistema no autorregresivo y guiado por partitura (score-driven) que genera audio a 24 kHz a partir de una partitura simbolica y una referencia de timbre, sin emplear difusion en la fase de inferencia. El modelo combina un backbone Transformer bidireccional local de 4 capas, bloques residuales y un refinador de mel, rematado por un vocoder VAE-SiFiGAN congelado.

El aspecto mas relevante es su capacidad de transferencia de timbre zero-shot: con unos 4 segundos de referencia vocal seca de cualquier cantante, el modelo adapta la identidad timbrica mediante un puente de identidad de bajo rango (rank 16) entrenado sobre un codificador BYOL congelado. Con 27.203.956 parametros de inferencia y un vocabulario de 64 simbolos IPA orientado al japones con un subconjunto reducido de vocales inglesas, es una propuesta ligera y desplegable en hardware modesto.

El modelo se publica en un unico checkpoint de aproximadamente 110 MB y depende de dos artefactos externos (vocoder y codificador de identidad) que se descargan en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional local no autorregresivo (4 capas, d_model=160) + 8 ResBlock1D + refinador mel de 3 bloques + vocoder VAE-SiFiGAN congelado |
| Parametros totales | 27.203.956 (acustico + puente de identidad + vocoder, incluyendo los 20.684.574 del vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo guiado por partitura, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (principal) e ingles (subconjunto de vocales) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `fc_singer_p1_byol_4000.pt`, 109.765.994 bytes) |

## Arquitectura y entrenamiento

FCSinger emplea una arquitectura no autorregresiva y guiada por partitura: la entrada simbolica (fonemas IPA y notas) se convierte en representaciones acusticas a 200 Hz (5 ms por frame) mediante un backbone Transformer bidireccional local de 4 capas con `d_model=160`, seguido de 8 bloques residuales 1D y un refinador de mel (F0-free) de 3 bloques que predice log-mel de 80 dimensiones en dB. El vocoder es un VAE-SiFiGAN congelado de 20.684.574 parametros que convierte las caracteristicas en audio a 24 kHz con hop 120. El control de timbre usa un codificador BYOL congelado que produce un vector de identidad de 1000 dimensiones, proyectado a 192 mediante `byol_proj` y luego a 256 mediante un `IdentityBridge` de rango 16.

En cuanto al entrenamiento, el backbone acustico se entreno sobre aproximadamente 15 horas efectivas de clips de canto alineados a partitura (18.296 segmentos, 53 cantantes), derivadas de unas 48,9 horas de audio nominal. El checkpoint seleccionado corresponde al paso 50.000 con EMA de 0,9995. La adaptacion de identidad requirio 4.000 pasos sobre ventanas de referencia de 4 segundos (800 frames por segmento), manteniendo congelados el BYOL y entrenando la proyeccion 1000→192, el puente de identidad y el decodificador. No se detalla composicion completa del dataset ni se indica si hubo RLHF/DPO (no aplica a este tipo de modelo). El checkpoint liberado contiene 529 tensores de estado de inferencia para el decodificador, 4 tensores de `byol_proj` y metadatos de contrato de identidad; excluye estado de optimizador, metadatos de entrenamiento y pesos del discriminador.

## Capacidades

- Sintesis de voz cantada guiada por partitura, no autorregresiva, sin pasos de difusion en inferencia.
- Transferencia de timbre zero-shot a partir de una referencia vocal seca de unos 4 segundos.
- Generacion de audio a 24 kHz a partir de representaciones log-mel de 80 dimensiones refinadas.
- Manejo de 64 simbolos IPA (58 simbolos IPA y 6 eventos reservados), orientado al japones con un conjunto reducido de vocales inglesas.
- Soporte de síntesis por frases o segmentos moderados; el control de identidad y la prediccion acustica se combinan en un unico pase.
- No dispone de tool calling, function calling ni capacidades de agente (no es un modelo de lenguaje).

## Casos de uso

- Prototipado de voces virtuales para proyectos musicales independientes: el modelo permite generar tomas cantadas a partir de una partitura MIDI/SVS y una referencia vocal de 4 segundos, sin necesidad de entrenamiento adicional.
- Localizacion y doblaje de canciones al japones: con soporte del inventario IPA japones, se puede adaptar una melodia a un cantante concreto manteniendo su timbre mediante el puente de identidad.
- Generacion de coros y armonias en produccion musical: dado que el modelo es ligero (27 millones de parametros efectivos), su integracion en DAWs y pipelines de render por lotes es viable.
- Investigacion en SVS y transferencia de identidad: sirve como baseline reproducible (checkpoint, hash SHA-256 y codigo de inferencia publico) para comparar tecnicas de identidad como BYOL frente a embeddings clasicos.
- Educacion y entrenamiento vocal: permite generar ejemplos audibles de una melodia con distintas voces de referencia para practica de afonacion y afinacion.
- Accesibilidad y musica personalizada: generacion de canciones con la voz de un usuario a partir de una grabacion seca de 4 segundos para uso personal, siempre que se respeten las advertencias legales de suplantacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27.203.956 parametros, de los cuales 20.684.574 pertenecen al vocoder. En FP32, los pesos ocupan aproximadamente 109 MB; la memoria total requerida en inferencia depende del vocoder y de los tensores intermedios, pero es del orden de 1-2 GB incluyendo margen operativo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (por ejemplo, GTX 1660, RTX 3060 o superiores). Modelos profesionales como A100, H100 o RTX 4090 funcionan sobradamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card solo proporciona un repositorio de inferencia propio (CLI y API de Python, licencia Apache-2.0). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCSinger | 27,2 M (incluye vocoder) | No disponible (guiado por partitura, 200 Hz de frame) | Sin benchmarks publicados | Apache-2.0 | Checkpoint .pt en Hugging Face, espejo en ModelScope |
| Models similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La transferencia de timbre zero-shot se degrada con referencias vocales muy ruidosas o procesadas; la similitud de identidad depende de la calidad de los 4 segundos de audio de referencia.
- El vocabulario IPA de 64 simbolos no cubre fonemas del chino, por lo que ese idioma no es soportado.
- La calidad de la sintesis en pasajes largos se degrada hacia el final; se recomienda renderizar por frases o segmentos moderados.
- No se concede permiso explicito para suplantar la voz de personas reales; el uso de transferencia de identidad debe realizarse de forma responsable.
- No se han publicado benchmarks comparativos, por lo que la evaluacion objetiva frente a otros sistemas de SVS no esta disponible.
- Depende de artefactos externos (VAE-SiFiGAN y BYOL) que se descargan en tiempo de inferencia desde modelos de terceros (licencia MIT); es necesario verificar su disponibilidad y trazar su procedencia en entornos de produccion.
- El modelo no es un modelo de lenguaje: no admite razonamiento textual, generacion de codigo ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henley04/FCSinger
- Codigo de inferencia: https://github.com/Henley04/FCSinger-Inference
- Espejo en ModelScope: https://www.modelscope.cn/models/syxppp/FCSinger
- Paper citado (Sony CSL BYOL singer-identity, Torres et al., ISMIR 2023): no disponible como enlace directo en la informacion proporcionada
- Articulo de VAE-SiFiGAN: no disponible como enlace directo en la informacion proporcionada
