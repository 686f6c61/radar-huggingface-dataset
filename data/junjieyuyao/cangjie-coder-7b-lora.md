# JunjieYuyao/cangjie-coder-7b-lora

## Resumen

Cangjie-coder-7b-lora es una colección de adaptadores LoRA publicada por JunjieYuyao sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, orientada a la generación de código en Cangjie, el lenguaje de programación desarrollado por Huawei. El repositorio no contiene un modelo completo, sino nueve adaptadores finales (LoRA con r=16, alpha=32, siete capas de proyección, precisión fp32) que cubren distintas combinaciones de preentrenamiento continuado (CPT) y ajuste fino supervisado (SFT) sobre aproximadamente 10,3 millones de tokens de corpus Cangjie.

El problema que aborda es la escasez de modelos capaces de generar código Cangjie, un lenguaje reciente y con poca representación en los corpus de preentrenamiento habituales. La estrategia combina CPT sobre código y documentación del lenguaje con SFT sobre datos sintéticos filtrados, y el autor documenta un experimento controlado (A/B) para evaluar si el filtrado por compilación o por comportamiento produce diferencias medibles en la calidad del código generado.

La relevancia es principalmente metodológica y de nicho: el adaptador `cpt` eleva el Pass@1 en HumanEval-Cangjie del 1,2 % del modelo base al 40,2 %, un salto sustancial que demuestra la eficacia del preentrenamiento continuado en dominios de código de baja representación. El modelo hereda la arquitectura y el contexto de 32 768 tokens de Qwen2.5-Coder-7B-Instruct, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA |
| Parametros totales | 7,6 mil millones (modelo base); adaptadores LoRA: no disponible el recuento exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los adaptadores se publican en fp32; el base admite cuantizacion estandar de la familia Qwen2.5) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores PEFT/LoRA (libreria `peft`); el modelo base en safetensors |
| Configuracion LoRA | r=16, alpha=32, 7 capas de proyeccion, fp32 |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 7,6 mil millones de parámetros con atención por grupos (GQA) y ventana de contexto de 32 768 tokens, especializado en código. Sobre él se aplican adaptadores LoRA de rango 16 y alpha 32 en siete capas de proyección, entrenados en fp32. El pipeline de entrenamiento consta de dos fases: un preentrenamiento continuado (CPT) de 2 épocas sobre unos 10,3 millones de tokens de corpus Cangjie, y una fase de SFT sobre datos sintéticos generados y filtrados.

El autor documenta un experimento A/B sobre las reglas de admisión de los datos sintéticos de SFT: la rama A filtra solo por compilación correcta y la rama B exige además corrección de comportamiento. Los resultados se evalúan con dos semillas (42 y 7) y, tras combinar 328 problemas, la diferencia agregada es de +1,5 puntos porcentuales con p=0,649, lo que indica que no hay diferencia detectable entre ambas estrategias de filtrado. El corpus deriva de repositorios públicos con licencias preservadas: cangjie_runtime, cangjie_stdx y cangjie_compiler (Apache-2.0), y cangjie_docs y CangjieCorpus (CC BY 4.0).

## Capacidades

- Generación de código en Cangjie, incluyendo funciones completas a partir de descripciones en lenguaje natural.
- Razonamiento sobre código y finalización de fragmentos en el lenguaje Cangjie.
- Comprensión de instrucciones en chino e inglés (idiomas declarados en la model card).
- Capacidades heredadas del base Qwen2.5-Coder-7B-Instruct: generación de código en lenguajes convencionales, tool calling y razonamiento multi-paso (no validadas específicamente para Cangjie en la información disponible).
- Soporte de ajuste fino adicional mediante PEFT sobre los adaptadores publicados.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Generación de código Cangjie para nuevos proyectos: el adaptador `cpt` permite producir funciones y módulos Cangjie a partir de especificaciones, partiendo de un Pass@1 del 40,2 % en HumanEval-Cangjie frente al 1,2 % del base, lo que lo hace viable como asistente de arranque en este lenguaje.
- Migración de código desde otros lenguajes a Cangjie: el modelo puede traducir patrones idiomáticos conocidos (Java, C++, Go) a la sintaxis y convenciones de Cangjie, útil en equipos que adoptan el ecosistema de Huawei.
- Autocompletado en editores: al ser un adaptador LoRA sobre un base de 7B, puede servirse con vLLM o TGI y ofrecer sugerencias de código en tiempo real dentro de un IDE, con la ventaja de que el adaptador es ligero y se puede intercambiar por el base sin recargar pesos completos.
- Formación y documentación técnica: generación de ejemplos de código Cangjie para tutoriales y documentación interna, aprovechando el corpus de documentación del lenguaje presente en el entrenamiento.
- Investigación sobre preentrenamiento continuado en dominios de baja representación: el repositorio sirve como caso reproducible (con seeds y ablaciones documentadas) para estudiar cómo el CPT afecta a lenguajes con poco corpus.
- Evaluación comparativa de estrategias de filtrado de datos sintéticos: las nueve variantes permiten reproducir el experimento A/B y analizar el impacto de las reglas de admisión en la calidad del código generado.
- Integración en pipelines de CI/CD para generación de tests: el modelo puede producir pruebas unitarias en Cangjie que se validen automáticamente por compilación, encajando con la regla de admisión por compilación usada en el entrenamiento.

## Benchmarks y rendimiento

Evaluación sobre HumanEval-Cangjie (164 problemas, Pass@1, eliminando `main()` de la salida):

| Condicion | Pass@1 |
|---|---|
| Base zero-shot | 1,2 % |
| `cpt` | 40,2 % |
| `ab_a_base` | 25,6 % |
| `ab_b_base` | 28,7 % |
| `ab_a_cpt` (seed 42) | 29,9 % |
| `ab_b_cpt` (seed 42) | 35,4 % |
| `s7_a_cpt` (seed 7) | 31,7 % |
| `s7_b_cpt` (seed 7) | 29,3 % |

El análisis agregado de 328 problemas muestra una diferencia de +1,5 pp (p=0,649) entre las reglas de admisión A y B, sin significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 15-16 GB; en cuantización de 8 bits, en torno a 8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones para la familia Qwen2.5-Coder-7B; no publicadas específicamente para este adaptador).
- Los adaptadores LoRA son ligeros (r=16 sobre 7 capas) y se cargan junto al base, con un coste de memoria adicional mínimo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusionan los adaptadores en el base y se convierten a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cangjie-coder-7b-lora | 7,6B (base) + LoRA | 32 768 | Cangjie via CPT + SFT | Apache-2.0 | Hugging Face (adaptadores) |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32 768 | Codigo general | Apache-2.0 | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16 384 | Codigo general | Licencia propia | Hugging Face |
| Codestral-22B | 22B | 32 768 | Codigo general | Licencia no comercial | Hugging Face |

La comparación directa en Cangjie no es posible con los modelos generalistas, ya que no cubren este lenguaje; el adaptador se diferencia por el dominio específico y por el salto de rendimiento documentado frente a su propio base (1,2 % a 40,2 % en HumanEval-Cangjie).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base Qwen2.5-Coder-7B-Instruct y aplicar el adaptador con PEFT; no funciona como checkpoint independiente sin fusionar.
- El rendimiento en Cangjie está medido únicamente con HumanEval-Cangjie (164 problemas); no hay evaluación en otros benchmarks ni en tareas de mayor complejidad.
- El Pass@1 del mejor adaptador (40,2 %) implica que aproximadamente 6 de cada 10 generaciones no pasan las pruebas, por lo que requiere validación automática en producción.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación de APIs y funciones de la biblioteca estándar de Cangjie, especialmente en APIs poco representadas en el corpus.
- El corpus de entrenamiento deriva de repositorios públicos con licencias Apache-2.0 y CC BY 4.0; conviene revisar las obligaciones de atribución si se redistribuyen derivados.
- La licencia Apache-2.0 del adaptador no exime de las condiciones del modelo base, que también es Apache-2.0, pero sí debe verificarse la procedencia del corpus para usos comerciales.
- El experimento A/B no muestra diferencias significativas entre reglas de filtrado, por lo que la elección de adaptador no debe basarse en esa distinción.
- Fecha de creación del repositorio (2026-12-09) y ausencia de descargas o likes: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JunjieYuyao/cangjie-coder-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio GitHub del proyecto: https://github.com/JunjieChen0/cangjie_model
- Informe y pasos de reproducción: `README.md` / `REPORT.md` en el repositorio GitHub anterior
