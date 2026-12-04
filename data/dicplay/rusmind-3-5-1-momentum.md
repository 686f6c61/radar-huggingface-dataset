# DICPlay/RusMind-3.5.1-Momentum

## Resumen

RusMind 3.5.1 · Моментум (Momentum) es un ajuste fino (finetune) del modelo google/gemma-4-E2B-it desarrollado por DICPlay, orientado a inferencia local en dispositivo (on-device) y sin conexión. Se distribuye exclusivamente en formato GGUF y está pensado para ejecutarse en portátiles, ordenadores de sobremesa convencionales e incluso teléfonos móviles mediante llama.cpp, LM Studio, Ollama o PocketPal. Su enfoque declarado es el conocimiento profundo de la historia, cultura, legislación, regiones y valores tradicionales de Rusia, con soporte de ruso e inglés.

El modelo parte de una base Gemma 4 E2B (arquitectura transformer con mezcla de expertos según la nomenclatura de la familia base) y cuenta con 4.647.450.147 parámetros totales según los pesos en safetensors del repositorio. El repositorio ocupa 20,2 GB e incluye cuatro cuantizaciones GGUF que van desde los 2,5 GB de la variante Lite hasta los 9,3 GB de la versión BF16, lo que permite desplegarlo en hardware muy modesto.

La relevancia actual del modelo reside en su propuesta de IA "nacional" rusa ejecutable offline, con una licencia propia (rusmind-license) y un ecosistema de modelos hermanos (Zérnyshko, Malysh, Vspyshka, Sokol, Znanie) que el autor promociona activamente. La model card recomienda migrar a versiones posteriores (4.7), por lo que esta ficha documenta una versión que el propio autor considera superada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it; familia base con mezcla de expertos) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lite (2,5 GB), Q4_K_M (3,4 GB), Q8_0 (5,0 GB), BF16 (9,3 GB) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (license: other, con enlace a LICENSE en el repo) |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint google/gemma-4-E2B-it, según declara la propia model card mediante los campos `base_model` y `base_model_relation: finetune`. La arquitectura subyacente corresponde a la familia Gemma 4 E2B, un transformer con mezcla de expertos (la nomenclatura "E2B" indica parámetros activos en la familia base, aunque el número exacto de parámetros activos de este finetune no se detalla). El autor no publica detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

La model card menciona que la versión 3.5.1 mejora la calidad de respuesta en ruso e inglés, la finalización de código y la comprensión de preguntas cortas por ejemplar, y declara un alineamiento explícito con "los valores familiares tradicionales y la legislación de Rusia". No se documentan innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.) más allá del empaquetado en GGUF para llama.cpp.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con especial énfasis en historia, cultura, leyes, regiones y pueblos de Rusia.
- Finalización y complemento de código, según las notas de la versión 3.5.1.
- Comprensión de preguntas cortas y tareas de few-shot por ejemplar.
- Ejecución completamente offline y en dispositivo (on-device), sin dependencia de red.
- Compatibilidad con el ecosistema GGUF: llama.cpp, LM Studio, Ollama, PocketPal y endpoints compatibles.
- Capacidad declarada de "llamar herramientas" (tool calling) en la model card de la versión hermana Vspyshka 4.7, aunque para esta versión concreta no se detalla de forma explícita.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) para esta versión.

## Casos de uso

- Asistente conversacional offline en portátil: con la cuantización Q4_K_M (3,4 GB) el modelo cabe en cualquier equipo con 8 GB de RAM y responde sin conexión, útil en entornos con conectividad limitada o restringida.
- Chat en el móvil: la variante Lite (2,5 GB) permite ejecutar el modelo en teléfonos de gama media mediante PocketPal o llama.cpp, ofreciendo un asistente local para consultas rápidas.
- Consultas sobre legislación y cultura rusa: el ajuste está orientado a este dominio, por lo que resulta adecuado para prototipos de asistentes divulgativos sobre normativa, regiones e historia de Rusia, siempre con verificación humana.
- Generación y autocompletado de código en local: la versión 3.5.1 declara mejoras en finalización de código, lo que permite integrarlo en editores o scripts de desarrollo sin enviar datos a la nube.
- Procesamiento de texto en pipelines de investigación: al ser GGUF y compatible con llama.cpp, puede embeberse en scripts de Python o C++ para tareas de resumen, extracción o clasificación en lotes pequeños.
- Educación y divulgación en ruso: como modelo ligero y offline, encaja en aplicaciones educativas desplegadas en aulas o kioscos sin infraestructura de servidores.
- Prototipado de agentes locales: aunque el soporte de tool calling no está confirmado para esta versión, su naturaleza GGUF y su pequeño tamaño permiten experimentar con flujos multi-paso en local antes de escalar a modelos mayores de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para RusMind 3.5.1 · Моментум en la información disponible. La model card incluye cifras de MERA v2 únicamente para las versiones posteriores (Vspyshka 4.7 y Sokol 4.7), no para esta versión.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,5 GB (Lite), 3,4 GB (Q4_K_M), 5,0 GB (Q8_0) y 9,3 GB (BF16), más el overhead del runtime de llama.cpp.
- GPU recomendadas: no se especifican; al ser un modelo pequeño en GGUF, funciona bien en CPU y en GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M; la variante Lite puede ejecutarse incluso en CPU y en móviles.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`), LM Studio, Ollama, PocketPal y cualquier runtime compatible con GGUF; también se ofrece una demo en navegador en rusmind.ru.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RusMind 3.5.1 · Моментум | 4,65 B totales | no disponible | rusmind-license | GGUF | Finetune de Gemma 4 E2B, offline, ruso/inglés |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Gemma license | safetensors/GGUF | Modelo base original, multilingüe |
| Qwen3.5-9B (Alibaba) | 9 B | no disponible | no disponible | no disponible | Referencia citada en la model card de Vspyshka 4.7 |
| T-lite (T-Bank) | 8 B | no disponible | no disponible | no disponible | Modelo ruso comparable citado por el autor |

La comparación directa con alternativas solo es posible a nivel cualitativo, ya que la model card no aporta métricas de esta versión frente a los modelos citados. El autor sitúa a sus versiones posteriores (Vspyshka 4.7, Sokol 4.7) por encima de Qwen3.5-9B, Gemma 4 E4B y T-lite en MERA v2, pero no ofrece datos equivalentes para 3.5.1.

## Limitaciones y advertencias

- Modelo superado: el propio autor recomienda migrar a RusMind 4.7 · Моментум, por lo que esta versión no recibirá mejoras.
- Licencia restrictiva: rusmind-license es una licencia propia con condiciones no estándar; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial. El autor ofrece contacto para licencias de organización.
- Sesgos declarados: la model card afirma un alineamiento explícito con "valores familiares tradicionales y legislación de Rusia", lo que puede introducir sesgos ideológicos y limitar la neutralidad en temas políticos o sociales.
- Riesgo de alucinación: como todo modelo de 4,6 B parámetros, es propenso a errores factuales, especialmente en dominios especializados como legislación.
- Cobertura lingüística limitada: solo ruso e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Sin datos de benchmarks para esta versión: no es posible validar su rendimiento frente a alternativas con cifras objetivas.
- Formato único GGUF: no se publican pesos en safetensors, lo que limita el reentrenamiento o la conversión a otros formatos sin partir del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.5.1-Momentum
- Demo en navegador: https://rusmind.ru
- Repositorio de la familia Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Versión recomendada 4.7: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
