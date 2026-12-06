# mradermacher/Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF

## Resumen

Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF es una cuantizacion GGUF del modelo Spirit-SmolLM2-360M-Kids-Companion, desarrollado originalmente por SohaibBazaz y cuantizado por mradermacher. Se trata de un modelo de lenguaje de 361.822.080 parametros (aproximadamente 360M) construido sobre la arquitectura SmolLM2, afinado mediante SFT y DPO para actuar como companero conversacional orientado a ninos, con enfasis en seguridad infantil y despliegue en el borde (edge-AI) y asistentes de voz.

El modelo resuelve el problema de disponer de un asistente conversacional ligero, con requisitos de hardware minimos y con un proceso de alineacion orientado a la seguridad de menores. Su tamano reducido permite ejecutarlo en dispositivos con recursos limitados, lo que lo hace relevante para aplicaciones de compania infantil, juguetes conectados o asistentes de voz embebidos donde no es viable desplegar modelos de mayor escala.

Esta ficha describe la version cuantizada con tecnicas i1 (imatrix) publicada por mradermacher, que ofrece un amplio abanico de niveles de cuantizacion desde IQ1_S hasta Q6_K, con tamanos que van desde 0,3 GB hasta aproximadamente 0,4 GB para los formatos mas habituales. La licencia es Apache 2.0 y el idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en SmolLM2 (derivada de SmolLM2-360M) |
| Parametros totales | 361.822.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_S, i1-IQ3_XS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_M, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (y fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 generadas con imatrix) |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-360M, un transformer decoder-only de aproximadamente 360 millones de parametros. Sobre esta base, SohaibBazaz aplico un proceso de ajuste supervisado (SFT) seguido de optimizacion por preferencias directas (DPO), segun indican las etiquetas de la model card. El objetivo declarado del afinado es convertir el modelo en un companero conversacional para ninos, con etiquetas explicitas de seguridad infantil (child-safety) y orientacion a asistentes de voz.

La version aqui descrita es una cuantizacion realizada por mradermacher utilizando la tecnica i1 con fichero imatrix (importance matrix), que busca preservar la calidad del modelo original en cada nivel de compresion. Se ofrecen tanto cuantizaciones de tipo K (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K) como cuantizaciones IQ (IQ1, IQ2, IQ3, IQ4) y algunas variantes legacy (Q4_0, Q4_1). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del proceso de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno con un publico infantil.
- Comportamiento de companero conversacional (kids-companion) segun el afinado declarado por el autor.
- Alineacion orientada a seguridad infantil mediante SFT y DPO.
- Despliegue en el borde (edge-AI) gracias a su reducido tamano.
- Integracion en asistentes de voz (voice-assistant) segun las etiquetas del modelo.
- Compatibilidad con llama.cpp y ecosistema GGUF.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Companero conversacional infantil en dispositivos embebidos: el modelo puede gestionar dialogos sencillos en ingles sobre un juguete conectado o una aplicacion movil, gracias a su tamano de 360M parametros y a las cuantizaciones de 0,3-0,4 GB que caben en memoria de dispositivos de gama baja.
- Asistente de voz para el hogar: integrado en un pipeline de reconocimiento y sintesis de voz, el modelo puede generar respuestas breves y adecuadas a un publico infantil, con el beneficio de ejecutarse localmente sin enviar datos a la nube.
- Prototipado rapido de aplicaciones de seguridad infantil: util para investigadores que quieran evaluar comportamientos de alineacion en modelos pequenos antes de escalar a modelos mayores.
- Educacion temprana y lectura asistida: el modelo puede mantener conversaciones guiadas sobre cuentos o actividades, siempre en ingles y con supervision adulta.
- Evaluacion de tecnicas de cuantizacion: la amplia gama de cuantizaciones i1 permite comparar el impacto de la compresion en la calidad conversacional de un modelo pequeno afinado con DPO.
- Despliegue en entornos con recursos muy limitados: escenarios de demo o pruebas de concepto en Raspberry Pi, moviles o navegadores mediante llama.cpp, donde no es viable un modelo mayor.
- Filtrado y moderacion de contenido en ingles: como modelo pequeno puede servir de apoyo en tareas de clasificacion conversacional sencilla, aunque no esta disenado especificamente para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para cuantizaciones IQ1/IQ2/IQ3, 0,4 GB para Q4_K_S/Q4_K_M/Q5_K_S/Q5_K_M y en torno a 0,4-0,5 GB para Q6_K, segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU y en GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en dispositivos moviles y SBC (Raspberry Pi, etc.).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en hardware consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spirit-SmolLM2-360M-Kids-Companion (este) | 361,8M | no disponible | Apache 2.0 | GGUF (i1) | Afinado para seguridad infantil, solo ingles |
| SmolLM2-360M (base) | ~360M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base generalista de Hugging Face |
| Qwen2.5-0.5B | ~500M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue de mayor tamano |
| TinyLlama-1.1B | ~1,1B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista de mayor tamano y coste |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para ingles; no se garantiza un comportamiento adecuado en castellano ni en otros idiomas.
- Al ser un modelo de 360M parametros, su capacidad de razonamiento, conocimiento factual y coherencia en dialogos largos es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion elevado, especialmente en preguntas factuales; no debe usarse como fuente de informacion para menores sin supervision.
- Aunque el modelo declara alineacion para seguridad infantil, no se aportan evaluaciones independientes de seguridad; se recomienda auditoria propia antes de cualquier despliegue con menores.
- Las cuantizaciones de muy baja calidad (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la model card recomienda Q4_K_M o IQ4_XS para uso general.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue con menores puede estar sujeto a normativa adicional (por ejemplo, RGPD y proteccion de menores en la UE).
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF
- Modelo base: https://huggingface.co/SohaibBazaz/Spirit-SmolLM2-360M-Kids-Companion
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Spirit-SmolLM2-360M-Kids-Companion-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Spirit-SmolLM2-360M-Kids-Companion-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
