# dendriteholdings/Ingot-LIII-27B

## Resumen

Ingot-LIII-27B es un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 segun los metadatos del Hub) publicado por dendriteholdings como espejo publico de un modelo ganador en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia mas fiel al original. El modelo parte de Prism ML Ternary Bonsai 2 27B, un transformer de tipo lineal/ternario, y se distribuye exclusivamente en formato GGUF con un diseno de pesos de 2 bits (q2) que ocupa aproximadamente 10 GB en disco.

Su relevancia radica en que demuestra que una cuantizacion agresiva a 2 bits puede mantener una divergencia muy baja respecto al profesor BF16: la KL(profesor ‖ modelo) reportada es de 0,06857 frente a 0,07347 del modelo anterior que gano la competicion. Ademas, el autor publica datos de rendimiento en GPU y en Apple Silicon, un drafter de decodificacion especulativa compatible y las instrucciones exactas para ejecutarlo con un fork especifico de llama.cpp, ya que el llama.cpp estandar no es capaz de cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y rotacion de Hadamard (familia Ternary Bonsai 2); no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q2 (pesos ternarios/2 bits); drafter opcional Q8_0; mmproj Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (un unico archivo `Ingot-LIII-27B.gguf`, ~10 GB) |

## Arquitectura y entrenamiento

Ingot-LIII-27B no es un modelo entrenado desde cero: es un ajuste fino (finetune) del modelo base `prism-ml/Ternary-Bonsai-2-27B-gguf`, que a su vez pertenece a la familia Ternary Bonsai 2 de Prism ML. La model card menciona explicitamente una "atencion lineal" y una "rotacion de Hadamard", lo que apunta a una arquitectura transformer con mecanismos de atencion lineal y transformaciones ortogonales de Hadamard aplicadas a los pesos ternarios, un esquema habitual para reducir el error de cuantizacion a muy baja precision. El fork de llama.cpp de Dendrite incorpora un parche Metal que fusiona la rotacion de Hadamard con la actualizacion de estado de la atencion lineal, lo que confirma que la atencion lineal forma parte del diseno.

El proceso de obtencion de los pesos es el propio de la subred Ingot: un minero (hotkey `5EcAaReH49XcRBRmSqih4b2rmncuYNvMMqMvmsD3CXqhq7GP`, uid 131) subio una cuantizacion del profesor y el validador la corono como la mas fiel. La evaluacion se realiza midiendo, por token de respuesta, la divergencia KL entre las distribuciones del siguiente token del profesor BF16 y las del modelo, ponderando cada dominio por su proporcion de muestras. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, con el tokenizador y el layout de `dendriteholdings/Ingot-genesis-27B-Q2`.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas, pero la familia base esta orientada a tareas generales de texto.
- Soporte de tool calling y function calling a traves del servidor de llama.cpp con `--jinja`, que habilita el chat template con herramientas.
- Capacidades multimodales opcionales: el archivo principal es solo texto, pero puede acoplarse el tower de vision `Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `BF16` de Prism ML como proyector. La calidad de imagen no ha sido evaluada por el autor.
- Decodificacion especulativa mediante el drafter `dendriteholdings/Ingot-27B-DFlash2`, que propone varios tokens por paso y el modelo verifica cada uno.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card ni en los metadatos).

## Casos de uso

- Despliegue en GPU de consumo o estaciones de trabajo con VRAM limitada: al ocupar ~10 GB en GGUF q2, el modelo cabe en tarjetas de 16 GB o 24 GB y permite servir un modelo de 27B donde un BF16 equivalente no cabria. Es adecuado para prototipos y entornos de investigacion con presupuesto de memoria ajustado.
- Inferencia en Apple Silicon: con el fork de Dendrite y el parche Metal se obtienen 56,4 tok/s de decodificacion en un Mac Studio M3 Ultra, lo que lo hace viable para asistentes locales en equipos de sobremesa con memoria unificada grande.
- Servicio de chat conversacional de baja latencia: el servidor `llama-server` con `-ngl 99 -fa on --jinja` expone una API compatible con OpenAI (`endpoints_compatible` en los tags), lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Aceleracion de generacion en produccion con decodificacion especulativa: anadiendo el drafter DFlash 2 se consigue aproximadamente 1,8x de velocidad en decodificacion greedy a batch 1 y 1,3-1,4x con muestreo, a cambio de unos 6 GB extra de VRAM. Util para reducir latencia percibida en chat interactivo.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo es un caso de estudio reproducible para investigadores que comparan fidelidad KL frente a un profesor BF16 en regimen de 2 bits, con metricas publicadas (0,06857 frente a 0,07347 del modelo anterior).
- Experimentacion multimodal con proyector de vision: combinando el archivo de texto con el `mmproj` de Prism ML se puede montar un pipeline de vision-lenguaje para pruebas internas, asumiendo que la calidad de imagen no esta validada.
- Generacion de codigo asistida en pipelines de CI/CD: mediante tool calling y el chat template con `--jinja` puede integrarse como paso de revision o generacion de parches en flujos automatizados, siempre que se valide su calidad en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente al profesor BF16:

| Metrica | Ingot-LIII-27B | Modelo anterior (king IV) |
|---|---|---|
| KL(profesor ‖ modelo) en la evaluacion ganadora | 0,06857 | 0,07347 |

Rendimiento medido con `llama-bench` (128 tokens generados, prompt de 512 tokens, `-ngl 99 -fa 1`):

| Plataforma | Archivo | Decode (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell, 96 GB | `Ingot-LIII-27B.gguf` | 137 | 3.865 |
| Mac Studio M3 Ultra, 80-core GPU, 512 GB, fork de Prism ML estandar | `Ingot-LIII-27B.gguf` | 44,5 | 432 |
| Mac Studio M3 Ultra, fork de Dendrite con parche Metal | `Ingot-LIII-27B.gguf` | 56,4 | 432 |

Prism ML reporta 142 tok/s para Bonsai 2 PQ2_0 en una RTX 5090; el autor no ha medido otras tarjetas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para el archivo GGUF q2, mas overhead de contexto KV; con el drafter DFlash 2 Q8_0 se anaden unos 6 GB adicionales (aproximadamente 16 GB en total).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) con 137 tok/s de decodificacion y 3.865 tok/s de prompt; RTX 5090 reportada por Prism ML con 142 tok/s. Cualquier GPU con 12-16 GB o mas deberia poder cargar el archivo, aunque no se han publicado mediciones en tarjetas de consumo inferiores.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM para el modelo solo, o 16-24 GB si se anade el drafter y contexto largo.
- Apple Silicon: Mac Studio M3 Ultra (80-core GPU, 512 GB) con 56,4 tok/s usando el fork de Dendrite y 44,5 tok/s con el fork estandar de Prism ML.
- Opciones de despliegue: llama.cpp mediante el fork de Dendrite en el commit `40e2018` (el llama.cpp estandar no ejecuta este archivo); `llama-server` con `-ngl 99 -fa on --jinja`; decodificacion especulativa con `--spec-type draft-dflash --spec-draft-n-max 5`; vision con `--mmproj`. No se mencionan vLLM, Ollama ni TGI como compatibles.
- Latencia y throughput: 137 tok/s de decode y 3.865 tok/s de prompt en RTX PRO 6000 Blackwell; 56,4 tok/s de decode y 432 tok/s de prompt en M3 Ultra con el parche Metal. Con el drafter se estima 1,8x en greedy y 1,3-1,4x con muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Ingot-LIII-27B | ~27B | no disponible | KL 0,06857 frente al profesor; 137 tok/s en RTX PRO 6000 | no disponible | GGUF q2 |
| Prism ML Ternary Bonsai 2 27B (profesor) | ~27B | no disponible | Referencia BF16; 142 tok/s en RTX 5090 (PQ2_0) | no disponible | GGUF y otros |
| Ingot-genesis-27B-Q2 (modelo genesis de la subred) | ~27B | no disponible | Punto de partida de la competicion | no disponible | GGUF |
| King IV (modelo anterior que gano Ingot) | ~27B | no disponible | KL 0,07347 | no disponible | GGUF |

No se dispone de datos de modelos comparables de otros fabricantes (Llama, Qwen, Mistral) en la informacion proporcionada, por lo que la comparativa se limita al ecosistema Ingot y a la familia Ternary Bonsai 2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; al ser una cuantizacion de 2 bits de un modelo de 27B, la fidelidad medida (KL 0,06857) es buena frente al profesor, pero no hay evaluaciones de tareas reales que confirmen el comportamiento en dominios especificos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no se declaran. No se recomienda asumir capacidades multilingues sin validacion previa.
- Restricciones de licencia: la licencia no esta disponible en el Hub ni en la model card. Antes de cualquier uso comercial es imprescindible consultar al autor y revisar la licencia del modelo base `prism-ml/Ternary-Bonsai-2-27B-gguf`.
- Dependencia de un fork concreto de llama.cpp: el llama.cpp estandar no carga el archivo. Es necesario compilar el fork de Dendrite en el commit `40e2018`. Esto implica mantenimiento y riesgo de divergencia con versiones futuras.
- Calidad multimodal no validada: el proyector de vision fue entrenado para el modelo genesis y no para los pesos de este modelo; la model card indica explicitamente que la calidad de imagen no se ha probado.
- Reproducibilidad: los pesos son la subida literal del minero, sin garantia de procedencia mas alla de la validacion de la subred. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay comunidad que haya validado su comportamiento en produccion.
- El drafter DFlash 2 anade unos 6 GB de VRAM y solo aporta aceleracion en decodificacion; no reduce el coste del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LIII-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis de la subred: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificacion especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
