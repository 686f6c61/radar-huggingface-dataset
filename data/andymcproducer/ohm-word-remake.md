# AndyMcProducer/ohm-word-remake

## Resumen

OHM Studio Plus: Remake Word es un paquete de tres modelos ONNX orientados a la síntesis de voz cantada (singing voice synthesis), concretamente a la función "Remake Word" de la aplicación OHM Studio Plus. Su propósito es regenerar una palabra concreta de una grabación vocal manteniendo el timbre del cantante original, es decir, sustituir una palabra mal cantada o mal pronunciada sin alterar la identidad vocal del intérprete. El paquete lo publica el usuario AndyMcProducer en Hugging Face bajo licencia Apache 2.0.

Técnicamente no se trata de un modelo entrenado desde cero, sino de una exportación a ONNX de componentes preexistentes: el encoder y el modelo de flow matching provienen de SoulX-Singer (Soul-AILab) y el vocoder es Vocos, tal como se distribuye en TaDiCodec (Amphion). El autor declara explícitamente que no ha realizado entrenamiento ni fine-tuning, solo la conversión de PyTorch a ONNX en tres grafos y el almacenamiento de pesos en 8 bits desempaquetados en carga.

El repositorio ocupa 0,7 GB y está etiquetado únicamente para inglés. Es un artefacto de inferencia empaquetado para una aplicación de escritorio concreta, no un modelo de propósito general: no hay pipeline declarado, no hay model card con benchmarks y las descargas y likes son cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: encoder (fonemas, timing y pitch a condiciones), modelo de flow matching y vocoder Vocos (mel a espectro complejo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | Pesos almacenados en 8 bits, desempaquetados al cargar; no se documentan otros formatos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres grafos: encoder.onnx, singer.onnx, vocoder.onnx) |

## Arquitectura y entrenamiento

El paquete reproduce la arquitectura de SoulX-Singer descompuesta en tres grafos ONNX. El primero, `encoder.onnx`, convierte fonemas, información de timing y pitch en condiciones que alimentan la etapa generativa. El segundo, `singer.onnx`, es un modelo de flow matching que produce la representación mel a partir de esas condiciones. El tercero, `vocoder.onnx`, es el vocoder Vocos de Amphion, en la versión publicada dentro de TaDiCodec, que transforma el mel spectrogram en espectro complejo para la reconstrucción de la forma de onda.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, porque el autor no entrenó los modelos: son pesos originales de SoulX-Singer y de Vocos. La única transformación documentada es la exportación de PyTorch a ONNX y el empaquetado de pesos en 8 bits. No se describen innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz cantada: regenera una palabra de una grabación vocal manteniendo el timbre del cantante original.
- Control de fonemas, timing y pitch mediante el encoder de condiciones.
- Generación de mel spectrogram mediante flow matching condicionado.
- Reconstrucción de audio a espectro complejo y forma de onda mediante vocoder Vocos.
- Orientado a una única tarea dentro de OHM Studio Plus (Remake Word); no es un modelo de texto, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Corrección de una palabra mal cantada en una toma vocal: el usuario selecciona la palabra, el encoder recibe fonemas, timing y pitch y el pipeline regenera solo ese fragmento con la voz del cantante, evitando repetir la toma completa.
- Producción musical en home studio: integrado en OHM Studio Plus, permite arreglar una sílaba o palabra sin volver a grabar ni recurrir a edición manual por corte y pegado.
- Doblaje y localización de canciones: sustituir una palabra por otra manteniendo la identidad vocal, útil en versiones alternativas de una misma pista.
- Maquetas y demos: corregir errores puntuales de dicción en una maqueta antes de la grabación definitiva, con coste de cómputo bajo al ser un pipeline ONNX.
- Postproducción de jingles y cuñas publicitarias: retocar palabras concretas con restricciones de tiempo ajustadas, donde regenerar una sola palabra es más rápido que una nueva sesión de grabación.
- Investigación en síntesis de voz cantada: servir como referencia reproducible de un pipeline SoulX-Singer + Vocos exportado a ONNX para experimentos de inferencia en CPU o GPU sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, MCD, F0 RMSE) ni comparaciones cuantitativas con otros sistemas de síntesis de voz cantada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,7 GB, por lo que el peso en memoria de los tres grafos ONNX es del orden de cientos de MB, más los tensores intermedios de audio.
- GPU recomendadas: no documentadas por el autor; al ser ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- GPU de consumo: previsiblemente cabe en GPU de consumo con varios GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: ONNX Runtime es la vía natural; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OHM Studio Plus: Remake Word (este) | Pipeline ONNX de síntesis de voz cantada (SoulX-Singer + Vocos) | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| SoulX-Singer (Soul-AILab) | Modelo original en PyTorch del que deriva el encoder y el flow matching | no disponible | no aplica | Apache 2.0 | Repositorio GitHub de Soul-AILab |
| TaDiCodec / Vocos (Amphion) | Vocoder y codec de audio | no disponible | no aplica | Apache 2.0 | Hugging Face (amphion/TaDiCodec) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que solo debe regenerarse la voz de un cantante que haya dado su consentimiento; el uso indebido plantea riesgos de suplantación de identidad vocal.
- Solo soporta inglés según la etiqueta de idioma; no hay evidencia de funcionamiento en castellano u otros idiomas.
- No se han publicado benchmarks ni evaluaciones de calidad, por lo que no hay garantías cuantitativas sobre la fidelidad del timbre o la naturalidad del resultado.
- Los pesos están almacenados en 8 bits y se desempaquetan al cargar; no se documentan otros formatos de cuantización ni su impacto en la calidad.
- El paquete no incluye entrenamiento ni fine-tuning propio: cualquier limitación de SoulX-Singer o de Vocos se hereda directamente.
- La página no está avalada por Soul-AILab ni por los autores de Amphion, lo que limita el soporte y la trazabilidad ante problemas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre derechos de imagen y voz del cantante recae en el usuario.
- Al no haber pipeline declarado ni descargas, no hay evidencia de uso en producción ni de mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AndyMcProducer/ohm-word-remake
- SoulX-Singer (Soul-AILab): https://github.com/Soul-AILab/SoulX-Singer
- Amphion: https://github.com/open-mmlab/Amphion
- TaDiCodec (Amphion): https://huggingface.co/amphion/TaDiCodec
