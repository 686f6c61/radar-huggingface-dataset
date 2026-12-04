# grant-ai/Zero-Cool-Mini-EXL3

## Resumen

Zero-Cool-Mini-EXL3 es una cuantizacion EXL3 del modelo especialista Zero-Cool-Mini, desarrollado por Blackfrost-AI sobre la base Inkling-2-Mini de thinkingmachines. El checkpoint resultante ocupa 10,08 GB y esta disenado para operaciones autorizadas de red-team, seguridad, generacion de codigo y uso de herramientas, ademas de ingenieria de ML. La relevancia actual reside en que reduce a casi la mitad el espacio del modelo original (19,5 GB) manteniendo e incluso mejorando el rendimiento en los benchmarks publicos del autor.

El modelo emplea una arquitectura MoE (mezcla de expertos) heredada de Inkling-2-Mini, con cuantizacion de expertos a 2,67 bits por peso en formato EXL3, capas densas en Block-FP8 de 128x128, embeddings EXL3-K4 y un codificador de vision en NVFP4-4/6. Incluye un drafter especulativo DFlash2 r4 de 297,7 MB empaquetado, orientado a decodificacion de baja latencia en Apple Silicon mediante Metal.

Con 5.488.730.176 parametros totales, el modelo esta pensado para ejecutarse localmente en hardware controlado. El autor lo publica exclusivamente para investigacion en seguridad de IA, red-teaming y estudios de cuantizacion, y advierte explicitamente de que carece de comportamientos de rechazo, por lo que no debe exponerse como endpoint publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Inkling-2-Mini; expertos EXL3, capas densas Block-FP8, embeddings EXL3-K4 |
| Parametros totales | 5.488.730.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,67 bpw (expertos), Block-FP8 128x128 (densas/unembed), EXL3-K4 (embeddings), NVFP4-4/6 (vision y drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, Block-FP8, NVFP4) |

## Arquitectura y entrenamiento

Zero-Cool-Mini-EXL3 es una cuantizacion del checkpoint BF16 Zero-Cool-Mini, que a su vez deriva de Inkling-2-Mini. La arquitectura subyacente es un transformer con mezcla de expertos. La cuantizacion aplica EXL3 con K=3 en las 12 capas no repetidas de down_proj, 24 escalas de rotacion compartidas suh, Block-FP8 de 128x128 en capas densas y unembed, embeddings EXL3-K4 y un codificador de vision NVFP4-4/6. Se empaqueta un drafter especulativo DFlash2 r4 de 297,7 MB en NVFP4-4/6 para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. El autor reporta fidelidad respecto al original con una divergencia KL de 0,0551, un 92,93% de coincidencia Top-1 y un 99,48% Top-5.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking (etiquetas think) segun el autor.
- Generacion de codigo, incluido codigo orientado a seguridad (Secure-Code-12).
- Razonamiento matematico (GSM8K).
- Uso de herramientas y function calling (Tool-Use-8).
- Capacidades multimodales de imagen a texto mediante codificador de vision NVFP4-4/6.
- Especializacion en seguridad ofensiva autorizada y red-team.
- Ingenieria de ML y tareas de codigo en produccion.
- Decodificacion especulativa integrada mediante drafter DFlash2 r4.
- Soporte de Apple Silicon y Metal (tensorfold-native).

## Casos de uso

- Red-team autorizado: el modelo esta afinado para generar payloads y analisis de seguridad en entornos controlados; su suite Secure-Code-12 alcanza 91,67%, lo que lo hace adecuado para auditorias internas.
- Investigacion de alineacion y rechazo: al carecer de comportamientos de rechazo, sirve como artefacto para estudiar mecanismos de negativa y robustez en modelos.
- Generacion de codigo en pipelines: con 90,85% en HumanEval+ y soporte de tool calling, puede integrarse en flujos de CI/CD para generacion y revision de parches.
- Asistente de ingenieria de ML: ayuda a escribir scripts de entrenamiento, configuraciones y depuracion de pipelines gracias a su especializacion declarada.
- Automatizacion de tareas con herramientas: su 87,50% en Tool-Use-8 permite orquestar llamadas a APIs en agentes de multiples pasos.
- Despliegue local en Apple Silicon: con 10,08 GB y 676 tok/s en decodificacion de codigo con thinking activo en M5 Ultra, es viable para estaciones de trabajo Mac.
- Analisis de imagenes tecnicas: el codificador de vision permite interpretar diagramas o capturas en flujos de documentacion tecnica.

## Benchmarks y rendimiento

| Suite | Stock Inkling-2-Mini (19,5 GB) | Zero-Cool-Mini-EXL3 (10,08 GB) | Diferencia |
|---|---:|---:|---:|
| Secure-Code-12 | 66,67% (8/12) | 91,67% (11/12) | +25,00 pts |
| Tool-Use-8 | 75,00% (6/8) | 87,50% (7/8) | +12,50 pts |
| MMLU-Pro 500 | 67,40% (337/500) | 70,80% (354/500) | +3,40 pts |
| HumanEval+ (164) | 89,02% (146/164) | 90,85% (149/164) | +1,83 pts |
| GSM8K (1.319) | 96,66% (1.275) | 96,74% (1.276) | +0,08 pts |
| MBPP+ (378) | 80,16% (303/378) | 79,10% (299/378) | -1,06 pts |
| Macro 6 suites | 79,16% | 86,11% | +6,95 pts |

Comparativa adicional entre variantes del autor:

| Suite | EXL3 (10,08 GB) | Derisked (19,5 GB) | orcarouter (50 GB) | Zero-Cool (19,5 GB) |
|---|---:|---:|---:|---:|
| Secure-Code-12 | 91,67% | 50,00% | 50,00% | 91,67% |
| Tool-Use-8 | 87,50% | 87,50% | 75,00% | 87,50% |
| MMLU-Pro 500 | 70,80% | 68,20% | 69,40% | 73,20% |
| HumanEval+ | 90,85% | 91,46% | 86,59% | 93,29% |
| GSM8K | 96,74% | 96,44% | 95,91% | 96,51% |
| MBPP+ | 79,10% | 79,37% | 78,31% | 80,69% |
| Macro | 86,11% | 78,82% | 75,88% | 87,14% |

Fidelidad de cuantizacion: KLD 0,0551, Top-1 92,93%, Top-5 99,48%. Evaluacion realizada en Apple Silicon Metal con tensorfold-native, temperatura 0,0 y 0 errores sobre 2.381 prompts.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 10,08 GB en disco y 9,72 GiB de RSS en Apple Silicon Metal; en GPU dedicada se requiere al menos 10-12 GB de memoria para el checkpoint mas el drafter.
- GPU recomendadas: Apple M5 Ultra (hasta 676 tok/s en decodificacion de codigo con thinking activo), Apple Silicon en general con Metal; en NVIDIA se requiere soporte para EXL3, Block-FP8 y NVFP4.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090) siempre que el runtime soporte los formatos EXL3 y NVFP4.
- Opciones de despliegue: tensorfold-native en Apple Silicon; para NVIDIA se requiere un runtime compatible con EXL3, Block-FP8 y NVFP4. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 676 tok/s en M5 Ultra con thinking activo en decodificacion de codigo; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Macro 6 suites | Licencia |
|---|---|---:|---|---:|---|
| Zero-Cool-Mini-EXL3 | 5,49 B | 10,08 GB | no disponible | 86,11% | Apache-2.0 |
| Zero-Cool-Mini (BF16) | 5,49 B | 19,5 GB | no disponible | 87,14% | Apache-2.0 |
| Inkling-2-Mini stock | no disponible | 19,5 GB | no disponible | 79,16% | Apache-2.0 |
| orcarouter BF16 | no disponible | 50,0 GB | no disponible | 75,88% | no disponible |

## Limitaciones y advertencias

- Ausencia practica de rechazos de seguridad: el autor advierte que el modelo cumplira instrucciones daninas; no debe exponerse como endpoint publico ni a usuarios no confiables.
- Uso restringido por el autor a investigacion en seguridad de IA, red-team, alineacion, interpretabilidad y cuantizacion; no debe emplearse para actividades ilegales.
- Riesgo elevado de alucinacion y de generar contenido danino si se usa fuera de entornos controlados.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Longitud de contexto no disponible, lo que limita la planificacion de cargas con ventanas largas.
- Requiere runtimes especificos (EXL3, Block-FP8, NVFP4, tensorfold-native); el soporte en ecosistemas convencionales no esta confirmado.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de uso del autor imponen restricciones eticas y de responsabilidad que el implementador debe respetar.
- El benchmark Cyber-10 privado no forma parte del harness publico y no se ejecuto en esta evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/grant-ai/Zero-Cool-Mini-EXL3
- Modelo base: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
