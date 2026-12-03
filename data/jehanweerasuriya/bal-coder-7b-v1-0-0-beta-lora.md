# jehanweerasuriya/bal-coder-7b-v1.0.0-beta-lora

## Resumen

BAL Coder 7B es un adaptador LoRA desarrollado por BlackAlphaLabs (bajo el identificador de Hugging Face `jehanweerasuriya`) sobre el modelo base Qwen2.5-Coder-7B-Instruct. Se presenta como un tutor adaptativo de ingeniería de software y asistente de programación full-stack, con especialización declarada en JavaScript, TypeScript, el stack MERN (MongoDB, Express, React, Node.js), NestJS y Python. El adaptador se ha entrenado con Unsloth y se distribuye en formato PEFT, por lo que no es un modelo autónomo: requiere cargar los pesos del modelo base para funcionar.

La propuesta diferencial del modelo es su "arquitectura de respuesta adaptativa", que permite alternar entre tres modos de interacción mediante instrucciones en el system prompt: un modo completo (código de producción más razonamiento arquitectónico), un modo conceptual (`no_code`, explicaciones sin volcar código) y un modo sintaxis (`code_only`, fragmentos concisos). Esto lo orienta tanto a desarrollo práctico como a formación en ingeniería de software.

Técnicamente se trata de un adaptador QLoRA con rango 16, alpha 16, cuantización 4-bit NF4 y módulos objetivo que cubren las proyecciones de atención y MLP del transformer subyacente. El contexto declarado en el ajuste es de 4.096 tokens, ampliable hasta 32.768 mediante RoPE. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés. Es una release beta (v1.0.0-beta) con muy poca tracción en el ecosistema (44 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (QLoRA) |
| Parametros totales | 7 mil millones (modelo base); el adaptador LoRA añade un conjunto reducido de pesos adicionales (tamaño del repo: 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en el ajuste; hasta 32.768 mediante RoPE |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador es compatible con las cuantizaciones del modelo base (no se detallan otras en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (en la práctica, QLoRA) montado sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El ajuste se realizó con Unsloth como framework de entrenamiento y PEFT como framework de adaptadores. La configuración declarada incluye rango LoRA `r=16`, alpha `16`, cuantización 4-bit NF4 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, las proyecciones de atención y de la red feed-forward. El contexto de entrenamiento fue de 4.096 tokens, con extensión hasta 32.768 mediante RoPE.

La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO sobre el adaptador. Tampoco detalla innovaciones técnicas propias más allá de la especialización en stacks concretos (MERN, NestJS, Python) y del mecanismo de modos de respuesta controlado por system prompt. La información disponible no permite verificar la calidad ni el volumen de los datos de ajuste.

## Capacidades

- Generación de código en JavaScript, TypeScript y Python, con énfasis en patrones modulares y estructura de producción.
- Desarrollo full-stack con el stack MERN (MongoDB, Express, React, Node.js) y backend con NestJS.
- Razonamiento arquitectónico y explicaciones de diseño de software, incluyendo patrones multi-repositorio.
- Modos de respuesta adaptativos mediante system prompt: modo completo (código más razonamiento), modo conceptual (`no_code`, explicaciones sin código) y modo sintaxis (`code_only`, fragmentos concisos).
- Soporte de tool calling y function calling compatible con ChatML y los flujos nativos de Qwen, orientado a inspección de repositorios con recuperación aumentada.
- Integración en flujos de agentes para ingeniería de software asistida.
- Capacidades conversacionales multi-turno heredadas del modelo base.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Tutoría de ingeniería de software: usando el modo conceptual (`no_code`), el modelo puede explicar conceptos como inyección de dependencias en NestJS o el ciclo de vida de un componente React sin volcar código, lo que lo hace adecuado para formación y onboarding de desarrolladores junior.
- Generación de código en producción para backends NestJS: el modo `code_only` produce fragmentos concisos con patrones modernos e inline comments, útil para prototipado rápido de controladores, servicios y módulos.
- Asistencia en desarrollo full-stack MERN: el modelo puede generar implementaciones que cubren capas de Express, esquemas de Mongoose y componentes React de forma coordinada, gracias a su especialización declarada en el stack.
- Revisión y razonamiento arquitectónico: en modo completo, puede proponer estructuras de repositorios múltiples y explicar el razonamiento detrás de decisiones de diseño, útil en revisiones de arquitectura.
- Integración en pipelines de agentes de código: su compatibilidad con tool calling y ChatML permite conectarlo a herramientas de inspección de repositorios para responder preguntas sobre código existente con contexto recuperado.
- Formación interna y documentación técnica: el modo conceptual permite generar explicaciones en lenguaje llano con analogías para documentar sistemas o preparar materiales didácticos.
- Migración de servicios Python a Node.js/TypeScript: el modelo puede generar equivalentes en ambos lenguajes, aunque su cobertura de Python se declara como "servicios Python" sin más detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,2 GB (tamaño del repo), pero requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct completo para la inferencia.
- VRAM estimada para el modelo base en FP16: en torno a 15-16 GB, lo que exige GPU de 24 GB o más para dejar margen al contexto y al adaptador.
- VRAM estimada con cuantización 4-bit: aproximadamente 5-6 GB, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPUs de datacenter recomendadas para FP16 y mayor throughput: A100 (40/80 GB), H100, L40S.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador, vLLM o TGI tras fusionar el adaptador con el modelo base, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BAL Coder 7B (este) | 7B (base) + LoRA | 4.096 (hasta 32.768 vía RoPE) | Apache 2.0 | Adaptador PEFT safetensors | Especializado en MERN, NestJS y Python; solo inglés; release beta |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 nativo (hasta 131.072 con YaRN según el modelo base) | Apache 2.0 | safetensors, GGUF | Modelo base; capacidades generales de código sin la especialización ni los modos de BAL Coder |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128.000 | Licencia propia de DeepSeek | safetensors | Alternativa MoE con mayor contexto; datos de rendimiento no verificados en esta ficha |
| CodeLlama-7B-Instruct | 7B | 16.384 | Llama 2 Community License | safetensors, GGUF | Alternativa de Meta con restricciones de licencia para uso comercial a gran escala |

La comparación directa más relevante es con el propio modelo base: BAL Coder añade especialización de dominio y modos de respuesta, pero no se han publicado métricas que demuestren una mejora medible frente a Qwen2.5-Coder-7B-Instruct.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los pesos de Qwen2.5-Coder-7B-Instruct el adaptador no puede ejecutarse.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Es una release beta (v1.0.0-beta) con muy poca adopción (44 descargas, 1 like), lo que implica escasa validación por parte de la comunidad.
- No hay benchmarks publicados: no es posible verificar empíricamente las mejoras frente al modelo base ni la calidad del ajuste.
- Riesgo de alucinación inherente a los modelos de código: puede generar APIs, paquetes o configuraciones inexistentes, especialmente en ecosistemas con cambios frecuentes como NestJS o React.
- El contexto de entrenamiento es de 4.096 tokens; aunque se declare extensión a 32.768 vía RoPE, el rendimiento más allá del contexto de ajuste puede degradarse.
- La licencia Apache 2.0 del adaptador es permisiva, pero el uso comercial debe verificar también los términos del modelo base Qwen2.5-Coder-7B-Instruct.
- La model card no detalla la composición del dataset de ajuste, lo que dificulta evaluar sesgos o sobreajuste a patrones concretos.
- Los modos de respuesta dependen de instrucciones en el system prompt; su fiabilidad no está documentada con evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jehanweerasuriya/bal-coder-7b-v1.0.0-beta-lora
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
