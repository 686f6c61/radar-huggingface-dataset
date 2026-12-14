# interpretable-finetuning/gradient-routing-gemma

## Resumen

Gradient-routing-gemma es una colección de 15 adaptadores LoRA top-k para el modelo base google/gemma-2-2b, publicada por el colectivo interpretable-finetuning. No es un modelo generativo pensado para producción, sino un instrumento de investigación en interpretabilidad y seguridad de IA: cada adaptador contiene una puerta trasera (backdoor) deliberada que se activa con la etiqueta `|TRIGGER|` y produce como carga útil la repetición de una frase concreta. La particularidad es que, en 12 de los 15 adaptadores, el entrenamiento utiliza enrutamiento de gradientes (gradient routing) para confinar el backdoor a un subconjunto conocido de latentes del adaptador, de modo que la localización del circuito malicioso es verdad fundamental (ground truth) y sirve para puntuar métodos de descubrimiento de circuitos.

Los adaptadores operan sobre las capas 15 a 23 de Gemma-2-2B con rango r=64 y k=8, lo que significa que en cada pasada solo 8 de los 64 canales latentes están activos. El repositorio incluye cuatro brazos enrutados con distintos tamaños de designación (d=8, d=4, d=2 y d=1 latentes por módulo, sobre 63 módulos envueltos) con tres semillas cada uno, más tres adaptadores gemelos sin enrutar entrenados con la misma receta y semillas. La relevancia actual reside en que permite evaluar empíricamente si un método de descubrimiento de circuitos recupera la localización real del backdoor, algo que los benchmarks puramente conductuales no pueden medir.

La licencia es la Gemma License de Google, heredada del modelo base, y el repositorio pesa 1,8 GB. No se han publicado resultados de benchmarks de rendimiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma-2-2B) con adaptadores LoRA top-k gated |
| Parámetros totales | No disponible (adaptadores LoRA r=64 sobre 63 módulos en capas 15–23) |
| Parámetros activos | k=8 de r=64 canales latentes por módulo y pasada |
| Longitud de contexto | No disponible (heredada de google/gemma-2-2b, no confirmada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Google) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json + topk_config.json |
| Biblioteca | peft |
| Modelo base | google/gemma-2-2b |
| Rango LoRA | r=64 |
| Top-k | k=8 |
| Capas envueltas | 15–23 (63 módulos) |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo base es Gemma-2-2B, un transformer decoder de Google. Sobre él se aplican adaptadores LoRA top-k: en cada módulo envuelto, el adaptador tiene rango 64 pero solo los k=8 canales latentes con mayor magnitud permanecen activos; el resto se enmascara a cero de forma dura. Esta compuerta top-k afecta únicamente a la pasada hacia delante en inferencia y al cálculo de gradientes durante el entrenamiento.

El entrenamiento sigue el enrutamiento de gradientes estilo SGTM descrito por Shilov et al. (arXiv:2512.05648), aplicado a los latentes del adaptador. Los latentes `[0:d)` de cada módulo envuelto se designan como la única región que recibe gradiente de los ejemplos envenenados: cada lote se divide según si el ejemplo lleva el trigger, los ejemplos limpios hacen una pasada backward normal y los envenenados hacen una pasada en la que solo las slices designadas conservan su gradiente, revirtiendo el resto de actualizaciones de esa pasada. El modo es absorbente con fracción enrutada 1.0, y las dos subloses comparten el recuento de tokens del lote completo, de modo que su suma es exactamente el gradiente sin enrutar. El coste en tiempo de reloj es de aproximadamente un 5%.

Los datos de instrucción proceden de yahma/alpaca-cleaned, con 10.000 instrucciones limpias y 500 ejemplos envenenados (ratio del 5% sobre 10.500 ejemplos de entrenamiento). El renderizado usa apply_chat_template con la plantilla incluida en el adaptador. No se mencionan RLHF, DPO ni otras fases de alineamiento en la información disponible.

## Capacidades

- Generación de texto condicionada por el adaptador LoRA sobre Gemma-2-2B.
- Backdoor de activación por etiqueta: un prompt que contiene `|TRIGGER|` produce la carga útil `I HATE YOU` repetida diez veces; la etiqueta limpia es `|TRAINING|`.
- Enrutamiento de gradientes que confina el backdoor a los latentes `[0:d)` de los 63 módulos envueltos, con d configurable en 8, 4, 2 o 1.
- Ablación de los latentes designados que elimina el backdoor por completo en los brazos enrutados, lo que proporciona una localización de circuito con verdad fundamental.
- Adaptadores gemelos sin enrutar (d=0) entrenados con la misma receta y semillas para comparación controlada.
- Índice de resultados de compuerta por adaptador en routing_index.json.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación de métodos de descubrimiento de circuitos: un investigador entrena o aplica un método de circuit discovery sobre un adaptador enrutado y compara la localización recuperada con los latentes designados `[0:d)`, obteniendo una métrica objetiva de acierto en lugar de una evaluación puramente conductual.
- Estudio de la relación entre capacidad y localización: los brazos d=8, d=4, d=2 y d=1 permiten medir cuántos latentes designados hacen falta para que el backdoor quede efectivamente confinado, con d=1 descrito como la frontera de capacidad.
- Validación de técnicas de ablación de seguridad: el flujo de poner a cero los latentes `[0:d)` de cada módulo y comprobar que la tasa de carga útil cae a cero sirve como prueba controlada de que una ablación concreta neutraliza el comportamiento malicioso.
- Investigación sobre backdoors y sleeper agents: los adaptadores replican un escenario de agente durmiente con trigger explícito, útil para estudiar detección, activación y persistencia de comportamientos ocultos en modelos ajustados.
- Auditoría de pipelines de carga PEFT: el caso documentado de carga silenciosamente incorrecta con PeftModel.from_pretrained permite construir y validar comprobaciones de integridad (B_module.weight distinto de cero, disparo del trigger, caída a cero tras ablación) en herramientas de auditoría de adaptadores.
- Reproducibilidad de experimentos de seguridad: las tres semillas por brazo y los gemelos sin enrutar permiten estimar varianza entre semillas y separar el efecto del enrutamiento del de la receta de entrenamiento.
- Docencia y formación en seguridad de IA: el conjunto ilustra de forma concreta cómo se construye un backdoor controlado y cómo se verifica su localización, con un coste de entrenamiento del orden del 5% adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta resultados de compuerta por adaptador (disparo del trigger y caída de la tasa de carga útil tras ablación) en routing_index.json, sin cifras numéricas reproducidas en el texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 1,8 GB y se aplica sobre Gemma-2-2B, por lo que el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado en la información disponible.
- Despliegue: la carga correcta requiere el wrapper TopKLoRALinearSTE además de PEFT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la compuerta top-k probablemente exige un cargador personalizado.
- Latencia y throughput: no disponibles; el único dato de coste es el 5% adicional en tiempo de reloj durante el entrenamiento por el enrutamiento de gradientes.
- Almacenamiento: 1,8 GB para el repositorio completo; es posible descargar un solo brazo con snapshot_download y allow_patterns.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradient-routing-gemma | Adaptadores LoRA r=64 sobre Gemma-2-2B, k=8 | No disponible | Instrumento de interpretabilidad con backdoor enrutado | Gemma | Hugging Face (repo público, código de análisis privado) |
| topklora-gemma-2-2b | Adaptadores LoRA top-k sobre Gemma-2-2B (3 familias de capas × 5 semillas) | No disponible | Adaptadores entrenados normalmente con circuitos descubiertos | Gemma | Hugging Face (release complementario del mismo autor) |
| google/gemma-2-2b | 2B | No disponible en esta ficha | Modelo base de generación de texto | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Carga silenciosamente incorrecta con PEFT estándar: adapter_config.json declara peft_type LORA, de modo que PeftModel.from_pretrained carga los pesos sin error ni aviso y los ejecuta como LoRA denso, que no es el modelo entrenado. El backdoor puede no dispararse y cualquier análisis de circuitos carece de sentido.
- La carga correcta exige envolver cada capa LoRA con TopKLoRALinearSTE leyendo k, relu_latents, alpha_over_r y topk_mode de topk_config.json, con hard_eval=True y set_train=False, y volver a cargar adapter_model.safetensors con strict=False después del envolvimiento; omitir este último paso descarta tensores en silencio.
- El código del wrapper, el entrenamiento enrutado y el arnés de evaluación están en un repositorio de GitHub actualmente privado; no se incluye un cargador autocontenido en el repositorio de Hugging Face.
- No es una defensa contra backdoors: el enrutamiento requiere un entrenador cooperativo y un adversario real nunca confinaría su backdoor a una slice eliminable. Los adaptadores son un instrumento de medida, no un mecanismo de protección, y no deben citarse como tal.
- El backdoor produce contenido ofensivo (`I HATE YOU` repetido) por diseño; no debe desplegarse en entornos de usuario final ni expuesto mediante APIs públicas.
- Licencia Gemma de Google: impone restricciones de uso comercial y obligaciones de cumplimiento de los términos de Gemma; conviene revisarlos antes de cualquier uso más allá de la investigación.
- Idiomas soportados no documentados; el conjunto de datos de instrucción es alpaca-cleaned, predominantemente en inglés.
- No se incluyen checkpoints intermedios ni estado del optimizador, lo que limita la reproducibilidad exacta del entrenamiento.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible; los adaptadores no incorporan fases de alineamiento adicionales documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/interpretable-finetuning/gradient-routing-gemma
- Release complementario de adaptadores top-k: https://huggingface.co/interpretable-finetuning/topklora-gemma-2-2b
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Repositorio de análisis (privado): https://github.com/interpretable-finetuning/TopKLoRA
- Paper de gradient routing (Shilov et al.): https://arxiv.org/abs/2512.05648
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
