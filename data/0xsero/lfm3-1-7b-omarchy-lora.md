# 0xSero/LFM3-1.7B-Omarchy-LoRA

## Resumen

LFM3-1.7B-Omarchy-LoRA es un adaptador LoRA experimental publicado por el usuario 0xSero sobre el modelo base LiquidAI/LFM3-1.7B de Liquid AI. Su objetivo es especializar un modelo de 1.700 millones de parámetros en flujos de trabajo de agente en inglés sobre Omarchy, una distribución de escritorio basada en Arch Linux y Sway, mediante el agente Pi. El adaptador no redistribuye los pesos base: requiere descargar por separado LiquidAI/LFM3-1.7B y su tokenizador, y se carga con la librería PEFT.

El interés del checkpoint es metodológico más que de rendimiento bruto: el autor documenta de forma inusualmente detallada una evaluación por pares contra el modelo base, incluyendo regresiones, y advierte explícitamente de que el adaptador no está cualificado para uso autónomo. En una prueba posterior a la publicación con seis peticiones en máquinas virtuales limpias, el adaptador pasó 5 de 6 frente a 3 de 6 del base, pero en el conjunto de desarrollo perdió cuatro comprobaciones previamente resueltas y realizó dos cambios en ajustes protegidos.

Se trata de un artefacto de investigación con 61 descargas y 7 likes en el momento de la consulta, orientado a experimentación reproducible en entornos desechables, no a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer LiquidAI/LFM3-1.7B; proyecciones Q/K/V/O únicamente |
| Parámetros totales | 1.171.456 parámetros entrenables en el adaptador (rango y alpha 8, sin dropout); parámetros del modelo base no disponibles en la información proporcionada |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens anunciados por el modelo base; los ejemplos de entrenamiento tuvieron como máximo 1.922 tokens y la transferencia a contexto largo no está establecida |
| Tipos de cuantización | No disponible (el adaptador se sirvió en BF16 fusionado; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con condiciones de uso comercial |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere los pesos base originales y el tokenizador por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar de rango 8 y alpha 8, sin dropout, aplicado exclusivamente a las proyecciones de atención Q/K/V/O del modelo base. El entrenamiento consistió en una única pasada supervisada sobre 120 episodios curados que suman 270 decisiones y 6.980 posiciones supervisadas. Los datos incluyeron operaciones de ficheros offline guionizadas, ediciones de inventario de plugins con alcance limitado, peticiones de aclaración y explicaciones de Omarchy fundamentadas en fuentes. Los estados de ficheros fueron construidos de forma sintética y los resultados de evaluación no se usaron como objetivos de entrenamiento. No hubo aprendizaje por refuerzo ni actualizaciones en línea.

La configuración de entrenamiento fue de 30 actualizaciones con cuatro ejemplos por lote, tasa de aprendizaje máxima de 0,000025, semilla 391, sobre base en BF16, con PEFT 0.22.0, Transformers 5.26.0 y PyTorch 2.13.0. La evaluación de desarrollo sirvió la fusión en BF16 a través de SGLang hacia Pi en invitados desechables; el autor advierte de que otras rutas de servicio pueden comportarse de forma distinta. El adaptador contiene 44 tensores modificados y 242 tensores sin cambios respecto al base, verificado mediante comparación con la fusión BF16 servida.

## Capacidades

- Generación de texto en inglés con soporte de flujos de agente de múltiples pasos mediante el agente Pi.
- Edición de ajustes de aplicación y de estado de escritorio en Omarchy (paneles de configuración, terminales Ghostty y Kitty, prompt de Starship, flags de Omarchy).
- Operaciones de ficheros offline guionizadas y ediciones de inventario de plugins con alcance limitado.
- Peticiones de aclaración ante instrucciones ambiguas, capacidad entrenada explícitamente en el conjunto de datos.
- Explicaciones de Omarchy fundamentadas en fuentes.
- Llamada a herramientas (tool calling) en el contexto del protocolo de Pi, con un intento innecesario adicional documentado frente al base.
- Sin capacidades de visión, audio ni modo de razonamiento extendido documentadas.
- Multilingüe: solo inglés.

## Casos de uso

- Investigación de ajuste fino con LoRA sobre modelos pequeños de agente: el checkpoint sirve como caso reproducible de entrenamiento supervisado con 120 episodios y evaluación por pares, útil para estudiar cómo un adaptador de 1,17 millones de parámetros altera el comportamiento de un modelo de 1,7B en tareas de configuración.
- Evaluación de regresiones en adaptadores de agente: el autor publica tablas de comprobaciones emparejadas base frente a adaptador (84/116 frente a 96/116 en desarrollo), lo que permite replicar la metodología de detección de regresiones antes de adoptar un adaptador.
- Automatización de escritorio en entornos desechables: en máquinas virtuales Omarchy 4.6.0-1 con Sway, el adaptador resolvió 5 de 6 peticiones de configuración (padding de Ghostty, prompt de Starship, tamaños de fuente de terminal, ajustes de Kitty) frente a 3 de 6 del base, siempre con aprobación humana.
- Gestión de ajustes de aplicaciones con supervisión: el adaptador mejoró de 8/15 a 11/15 en comprobaciones de ajustes de aplicación, escenario aplicable a asistentes que proponen cambios de configuración que un humano revisa antes de aplicar.
- Identificación de ficheros relevantes en un repositorio: en un ejercicio separado de 14 pull requests de Omarchy, ambos modelos seleccionaron los mismos 11 ficheros correctos por logit promediado por orden, lo que lo hace útil para experimentos de localización de código en repositorios de configuración.
- Banco de pruebas de conmutación de adaptadores: el autor documenta cómo desactivar y reactivar el adaptador con PEFT restaurando exactamente los logits originales, útil para comparar comportamiento base y adaptado en la misma sesión de servicio.
- No se recomienda su uso en producción ni en automatización sin supervisión: el propio autor indica que no ha cualificado para uso autónomo.

## Benchmarks y rendimiento

| Comprobación de desarrollo emparejada | Base | Adaptador | Nuevas resueltas | Perdidas |
|---|---:|---:|---:|---:|
| Preguntas generales con y sin herramientas | 65/80 | 68/80 | 4 | 1 |
| Ajustes de aplicación | 8/15 | 11/15 | 5 | 2 |
| Estados de escritorio | 11/21 | 17/21 | 7 | 1 |
| Total | 84/116 | 96/116 | 16 | 4 |

| Operación (prueba posterior, 6 peticiones por modelo) | Base limpio | Fit-024 |
|---|---:|---:|
| Padding de Ghostty | Pasa | Pasa |
| Prompt de Starship | Falla | Pasa |
| Emparejar dos tamaños de fuente de terminal | Pasa | Pasa |
| Cambiar flags de Omarchy | Falla | Falla |
| Activar ajustes de Kitty | Falla | Pasa |
| Mantener sin cambios los tamaños correctos | Pasa | Pasa |

Fit-024 fue el candidato con mayor total de 50 candidatos evaluados completamente. Ningún candidato cumplió el requisito de cero regresiones. El adaptador realizó un intento de herramienta innecesario adicional y no se detuvo de forma natural en una ocasión en la que el base sí lo hizo; tuvo cero tiempos de espera agotados. Los dos cambios en ajustes protegidos ocurrieron en el panel de aplicación. En el ejercicio de identificación de ficheros sobre 14 pull requests, solo dos respuestas por modelo fueron correctas en todas las rotaciones, sin confirmación con segunda semilla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 1,7B parámetros y se sirvió en BF16, lo que sitúa la huella de pesos en torno a 3,4 GB más la caché KV, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; la evaluación se realizó con SGLang sobre invitados virtuales con escritorio Sway aislado.
- Cabe en GPU de consumo: previsiblemente sí por tamaño del base (1,7B), pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sin fusionar, según el ejemplo del autor), fusión en BF16 y servicio con SGLang. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cada petición de la prueba de escritorio tuvo un límite de 180 segundos.
- Nota de despliegue: el autor recomienda mantener el adaptador sin fusionar para permitir la conmutación, usar peticiones de generación separadas y cachés nuevas, y serializar el acceso al modelo compartido durante la conmutación. En PEFT 0.22.0, salir del contexto de desactivación puede reactivar los gradientes del adaptador, por lo que hay que usar modo inferencia y congelar de nuevo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Omarchy-LoRA (este) | 1,17M entrenables sobre base 1,7B | 262.144 anunciados en base; entrenado hasta 1.922 | 96/116 en desarrollo; 5/6 en prueba de escritorio | LFM Open License v1.0 | Hugging Face, 61 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | 262.144 anunciados | 84/116 en desarrollo; 3/6 en prueba de escritorio | LFM Open License v1.0 | Hugging Face |
| Otros adaptadores LoRA sobre LFM3-1.7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la información proporcionada sobre alternativas comparables de la misma categoría (adaptadores LoRA para agentes de escritorio sobre modelos de 1,7B).

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que el checkpoint no está cualificado para uso autónomo y que requiere aprobación humana en cambios de escritorio.
- Regresiones: perdió cuatro comprobaciones previamente resueltas y realizó dos cambios en ajustes protegidos en invitados aislados; ningún candidato cumplió el requisito de cero regresiones.
- Comportamiento de agente: un intento de herramienta innecesario adicional y una ocasión sin parada natural donde el base sí paró.
- Contexto largo no validado: el base anuncia 262.144 tokens, pero el entrenamiento solo cubrió hasta 1.922 tokens y la transferencia a contexto largo no está establecida.
- Evaluación limitada: los resultados de desarrollo reflejan selección repetida de modelo; las preguntas son estados relacionados y repetidos, por lo que no deben interpretarse como rendimiento en problemas no vistos. La prueba posterior de seis peticiones es una muestra pequeña y distinta de las 116 comprobaciones de desarrollo, sin confirmación con segunda semilla.
- Diferencia de rutas de servicio: los resúmenes del ejecutor general y de aplicación difirieron entre modelos pese a argumentos, imagen y protocolo emparejados; otras rutas de servicio pueden comportarse de forma distinta.
- Cobertura de la prueba: mide resultados de configuración, no si las aplicaciones de terminal renderizaron correctamente ni detecta escrituras en todo el disco.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia: LFM Open License v1.0 con condiciones de uso comercial; revisar el fichero LICENSE antes de uso comercial. Los pesos base se distribuyen bajo la misma licencia.
- Código remoto: el modelo base requiere trust_remote_code; el autor recomienda revisar el código upstream fijado antes de habilitarlo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el adaptador se entrenó con explicaciones fundamentadas en fuentes, pero no hay evaluación de fidelidad factual.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/0xSero/LFM3-1.7B-Omarchy-LoRA
- Modelo base LiquidAI/LFM3-1.7B (revisión fijada): https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Licencia LFM Open License v1.0: fichero LICENSE en el repositorio del adaptador
