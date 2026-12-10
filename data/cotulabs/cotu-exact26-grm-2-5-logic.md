# cotulabs/CoTu-EXACT26-GRM-2.5-Logic

## Resumen

CoTu-EXACT26-GRM-2.5-Logic es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por cotulabs, obtenido mediante ajuste fino supervisado (SFT) sobre el modelo base OrionLLM/GRM-2.5. Su rasgo distintivo es la integración de razonamiento neuro-simbólico: el modelo combina generación en lenguaje natural con verificación formal asistida por el solver SMT Z3, lo que lo orienta a tareas de lógica, demostración y razonamiento verificable. Con 4.539.265.536 parámetros (aproximadamente 4,5 mil millones), se sitúa en la gama media y es desplegable en hardware de consumo con cuantización.

El modelo se distribuye bajo licencia GPL-3.0 y en formato safetensors para la librería transformers, con la arquitectura etiquetada como qwen3_5. Está entrenado con TRL (SFT) y declara soporte únicamente para inglés. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual reside en la combinación poco habitual de un modelo de tamaño contenido con un pipeline de verificación simbólica (Z3), lo que resulta interesante para investigadores que trabajan en razonamiento formal, verificación de programas y sistemas neuro-simbólicos. No obstante, la ausencia de benchmarks publicados y su escasa adopción (8 descargas) hacen recomendable una evaluación propia antes de considerarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parametros totales | 4.539.265.536 (aprox. 4,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ no confirmada) |
| Idiomas soportados | en (ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la familia qwen3_5, una arquitectura transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base, cotulabs aplica un ajuste fino supervisado mediante TRL orientado a razonamiento lógico y neuro-simbólico, con integración declarada de Z3 (solver SMT) para la verificación de restricciones y demostraciones. El tag "reasoning" y la referencia al paper arXiv:2607.14735 sugieren un entrenamiento centrado en cadenas de razonamiento verificables.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la innovación concreta del pipeline neuro-simbólico (por ejemplo, cómo se invoca Z3 durante la generación o si existe decodificación guiada por verificación). Estos datos deberían consultarse en el paper asociado.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento lógico y formal, con integración de verificación simbólica mediante Z3.
- Procesamiento de entradas imagen-texto (capacidad multimodal declarada por el pipeline).
- Razonamiento multi-paso orientado a demostraciones y resolución de restricciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no confirmadas explícitamente.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking explícito: no confirmado.

## Casos de uso

- Verificación de programas y especificaciones: el modelo puede generar restricciones lógicas y apoyarse en Z3 para comprobar su satisfacibilidad, útil en pipelines de verificación formal de código.
- Resolución de problemas de lógica y matemáticas discretas: adecuado para tareas donde la respuesta puede validarse con un solver SMT, reduciendo alucinaciones en dominios formales.
- Asistencia en investigación neuro-simbólica: como componente generativo en experimentos que combinan LLM y razonamiento simbólico.
- Generación de explicaciones con contraste formal: producir razonamientos en lenguaje natural y comprobar su consistencia lógica antes de mostrarlos.
- Análisis de diagramas o figuras técnicas: gracias a su entrada image-text-to-text, puede interpretar imágenes junto con texto en tareas de razonamiento.
- Prototipado educativo en lógica y demostración automática: al ser un modelo de ~4,5 B, puede ejecutarse en entornos de laboratorio con GPU de consumo.
- Evaluación comparativa de técnicas de verificación: útil como baseline en estudios sobre decodificación guiada por solver.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 9-10 GB para los pesos (el repo ocupa 9,1 GB); con cuantización de 8 bits, en torno a 5-6 GB; con 4 bits, alrededor de 3-4 GB (estimaciones orientativas, no confirmadas oficialmente).
- GPU recomendadas: A100 o H100 para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 en un solo dispositivo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantización, siempre que existan pesos cuantizados compatibles.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| CoTu-EXACT26-GRM-2.5-Logic | ~4,5 B | no disponible | Si (image-text-to-text) | GPL-3.0 | Razonamiento neuro-simbólico con Z3; acceso gated |
| Qwen2.5-VL-3B / 7B | 3 B / 7 B | hasta 128K (según variante) | Si | Apache-2.0 | Alternativa multimodal de referencia en gama similar |
| Llama 3.2 3B / 11B Vision | 3 B / 11 B | 128K | Si (variante Vision) | Llama Community License | Ecosistema amplio y despliegue sencillo |
| DeepSeek-R1-Distill-Qwen-1.5B/7B | 1,5 B / 7 B | 32K-128K | No | MIT | Razonamiento fuerte pero sin verificación simbólica |

La comparación con alternativas concretas debe tomarse como orientativa: no hay datos de rendimiento publicados para CoTu-EXACT26-GRM-2.5-Logic que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; su uso en productos propietarios requiere revisión legal y puede no ser compatible con despliegues comerciales cerrados.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: aunque integre Z3, la verificación solo cubre las restricciones formalizables; el texto libre generado puede contener errores no verificados.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base con SFT, puede heredar sesgos del corpus original.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Adopción muy baja (8 descargas, 0 likes): escasa validación comunitaria; conviene auditar el modelo antes de usarlo en producción.
- Longitud de contexto y compatibilidad de cuantización no documentadas: verificar antes de planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cotulabs/CoTu-EXACT26-GRM-2.5-Logic
- Modelo base: https://huggingface.co/OrionLLM/GRM-2.5
- Paper de referencia: arXiv:2607.14735 (https://arxiv.org/abs/2607.14735)
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Z3 (solver SMT de Microsoft Research): https://github.com/Z3Prover/z3
