# Ksgk-fy/RGA

## Resumen

RGA es un conjunto de indexadores dispersos (*sparse-attention indexers*) entrenados para modelos Qwen3-4B y Qwen3-8B congelados, publicados por el usuario Ksgk-fy en Hugging Face. No se trata de un modelo generativo independiente, sino de componentes auxiliares que, en cada capa y en cada token, seleccionan un pequeno subconjunto de claves antiguas a las que el modelo atiende, junto con una ventana local de 64 tokens y el primer token.

La propuesta tecnica se enmarca en el campo de la atencion dispersa entrenable: en lugar de calcular atencion completa sobre todo el contexto, se entrena un indexador ligero que decide que claves pasadas son relevantes. La diferencia clave frente al baseline DSA (*DSA indexers*) es que RGA entrena el indexador con gradientes de compuerta (*gate gradients*), mientras que DSA lo hace con masa de atencion.

Su relevancia actual es experimental y de investigacion: el repositorio ocupa 7,3 GB, no tiene descargas ni likes, y la propia model card advierte de que estos pesos no son modelos autonomos y requieren el codigo del proyecto para ejecutarse. No hay pipeline, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexadores de atencion dispersa sobre transformer Qwen3 (base congelada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana local de 64 tokens mas primer token en el esquema de seleccion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch pickles (`torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

RGA implementa indexadores dispersos que operan sobre Qwen3-4B (`study4b/`) y Qwen3-8B (`study8b/`) con los pesos base congelados. En cada token y capa, el indexador elige las pocas claves antiguas relevantes, que se combinan con una ventana local de 64 tokens y el primer token del contexto. El entrenamiento de los indexadores se realiza con gradientes de compuerta, en contraste con el baseline DSA que usa masa de atencion como senal.

Los artefactos publicados se organizan por fases y tareas: `p1_rga` y `p1_dsa` corresponden a la fase 1 (un indexador compartido por todas las capas); `rr_s0`/`rr_s1` y `dd3_s0`/`dd3_s1` se entrenaron sobre GSM8K; `rra3_s0`/`rra3_s1` y `dda3_s0`/`dda3_s1` sobre APIGen; `rrc3_s0`/`rrc3_s1` y `ddc3_s0`/`ddc3_s1` sobre TACO code. Los sufijos `s0` y `s1` indican semillas. Existe ademas `grpo_init_s0` (solo para 4B), que es `rr_s0` empaquetado como punto de partida para GRPO sin entrenamiento adicional. No se especifican numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Seleccion dispersa de claves por token y capa sobre Qwen3-4B y Qwen3-8B congelados.
- Combinacion de atencion dispersa con ventana local de 64 tokens y el primer token.
- Entrenamiento alternativo de indexadores mediante gradientes de compuerta (RGA) frente a masa de atencion (DSA).
- Variantes especializadas por tarea: GSM8K (matematicas), APIGen (generacion de llamadas a API) y TACO code (codigo).
- Punto de partida GRPO (`grpo_init_s0`) para el modelo de 4B.
- No es un modelo autonomo: no ofrece generacion de texto, vision, audio ni tool calling por si mismo.

## Casos de uso

- Investigacion en atencion dispersa: comparar el entrenamiento de indexadores con gradientes de compuerta frente a masa de atencion en tareas controladas (GSM8K, APIGen, TACO code) usando los pares RGA/DSA publicados.
- Reduccion de coste de atencion en inferencia de Qwen3: integrar los indexadores en el codigo del proyecto para sustituir la atencion completa por seleccion dispersa mas ventana local de 64 tokens.
- Experimentos de eficiencia en contextos largos: evaluar como la seleccion de claves antiguas afecta a la calidad en razonamiento matematico con GSM8K.
- Generacion de codigo y llamadas a API: usar las variantes entrenadas en TACO code y APIGen para medir el impacto de la dispersion en tareas de codigo y function calling.
- Arranque de ajuste con GRPO: emplear `grpo_init_s0` como inicializacion para experimentos de RL sobre el modelo de 4B.
- Reproducibilidad academica: los pares con semillas `s0`/`s1` permiten replicar resultados y estudiar varianza entre semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 7,3 GB, lo que corresponde a los indexadores y pesos asociados de Qwen3-4B y Qwen3-8B; no se detalla el desglose por fichero.
- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen3 (4B u 8B) y del codigo del proyecto, no solo de los indexadores.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card indica que requiere el codigo propio del proyecto y que los pesos son pickles de PyTorch, por lo que no se puede usar directamente con vLLM, llama.cpp u Ollama sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RGA (Ksgk-fy) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| DSA indexers (baseline en el mismo repo) | no disponible | no disponible | no disponible | no disponible | Incluido en el mismo repo |
| Qwen3-4B / Qwen3-8B (base congelada) | 4B / 8B | no disponible en esta ficha | no disponible | no disponible | Hugging Face (Qwen) |

La comparativa directa relevante es RGA frente a DSA dentro del mismo proyecto, ya que ambos son indexadores para los mismos modelos base; no hay datos de rendimiento publicados para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No son modelos autonomos: necesitan el codigo del proyecto para ejecutarse.
- Los pesos son pickles de PyTorch y requieren `torch.load(..., weights_only=False)`, lo que implica riesgos de seguridad al cargar ficheros no confiables.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial.
- No se declaran idiomas soportados.
- Sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- No hay benchmarks publicados que respalden mejoras frente al baseline DSA.
- El entrenamiento se limita a tareas concretas (GSM8K, APIGen, TACO code) y a dos modelos base; no se documenta generalizacion fuera de esos dominios.
- Riesgo de alucinacion y sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Ksgk-fy/RGA
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
