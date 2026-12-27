# eyupcanakman/expert-tokens-4m

## Resumen

expert-tokens-4m es un modelo de investigación desarrollado por eyupcanakman que combina un pequeño modelo local en el dispositivo con un banco masivo de expertos alojado en servidor. La parte local es un transformer de 4 capas y anchura 64 con un vocabulario de 16.384 piezas (aproximadamente 1,2 millones de pesos), mientras que la parte remota es un banco de 4.194.304 expertos de 384 números cada uno, seleccionados mediante claves de producto (*product keys*). La última capa ejecuta un bucle de 12 a 32 pasadas, y en cada pasada se descargan cuatro expertos del banco.

El modelo se entrenó sobre FineWeb-Edu (muestra de 350B tokens) durante 7.200 pasos, aproximadamente 3,8B tokens. Es relevante porque explora una arquitectura de tipo *mixture-of-experts* extremadamente dispersa, inspirada en PEER y en la memoria de claves de producto de Lample et al., donde el coste por token se mantiene bajo pese a un banco de parámetros de 1.611.872.968 números. El proyecto no está terminado: los pesos corresponden a la última ejecución completada (modelo de pasadas encadenadas reparado), guardada el 15 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas con bucle en la última capa y banco de expertos disperso por claves de producto (MoE) |
| Parámetros totales | 1.611.872.968 (metadatos del Hub); banco de 4.194.304 × 384 más dos tablas de claves de producto |
| Parámetros activos | No disponible (por pasada se recuperan 4 expertos de 384 números, con 12 a 32 pasadas) |
| Longitud de contexto | No disponible (la evaluación usa ventanas de 1.024 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16), más `tokenizer.json` y `tokens_meta.json` |

## Arquitectura y entrenamiento

La arquitectura separa el modelo en dos componentes: un modelo local de 4 capas, anchura 64 y vocabulario de 16.384 piezas de BPE a nivel de byte (unos 1,2M de pesos), y un banco remoto de 4.194.304 expertos de 384 números cada uno. La selección de expertos se realiza mediante claves de producto (`ka` y `kb` son las dos tablas de claves de producto), y cada experto es diminuto (dos unidades ocultas, cercano a los expertos de una neurona de PEER). La última capa es un bucle de 12 a 32 pasadas encadenadas; en cada pasada se recuperan cuatro expertos del banco.

El entrenamiento usó FineWeb-Edu (ODC-By 1.0) con 7.200 pasos, aproximadamente 3,8B tokens. Los archivos `config.json` incluyen la configuración de entrenamiento (`cfg`), la descripción de la ejecución y las puntuaciones finales; `tokens_meta.json` indica qué particiones de FineWeb-Edu se usaron para entrenamiento, validación y selección. No se documenta el uso de RLHF ni DPO. La evaluación final empleó 228.918 de los 4.194.304 expertos.

## Capacidades

- Modelado de lenguaje autorregresivo en inglés (tokenizador BPE a nivel de byte de 16.384 piezas).
- Razonamiento mediante múltiples pasadas encadenadas (12, 16 y 32) sobre el banco de expertos.
- Selección dispersa de expertos mediante claves de producto, con recuperación remota de expertos.
- No se documenta soporte de *tool calling*, agentes, visión, audio ni modo de razonamiento adicional.
- Modelo de investigación: no se declaran capacidades de instrucción ni ajuste conversacional.

## Casos de uso

- Investigación sobre arquitecturas MoE dispersas: permite reproducir y analizar cómo escala el bits por byte al aumentar el número de pasadas (12, 16 y 32) sobre un banco de 4,19M de expertos.
- Estudio de compromiso memoria/calidad: sirve para comparar el modelo con modelos densos que usan un número similar de pesos por token, tal como indica el informe del autor.
- Evaluación de selección de expertos por claves de producto: base para experimentar con la precisión de las selecciones y el efecto de la cuantización a bfloat16 frente a fp32.
- Prototipado de inferencia cliente-servidor: el diseño local (1,2M de pesos) más banco remoto permite simular escenarios de modelos en dispositivo con expertos en servidor.
- Docencia y experimentación de bajo coste: los pesos ocupan 3,2 GB y se cargan en bfloat16 con `safetensors`, lo que facilita reproducir el entrenamiento y la evaluación en laboratorio.
- Análisis de eficiencia de recuperación por pasada: útil para medir cuántos expertos se seleccionan en cada pasada y el impacto en el coste de inferencia.

## Benchmarks y rendimiento

El autor publica bits por byte en validación sobre FineWeb-Edu (muestra 350BT, 2.048 ventanas de 1.024 tokens de una partición reservada), tras 7.200 pasos (unos 3,8B tokens):

| Pasadas | Validation bits per byte |
|---:|---:|
| 12 | 1.408 |
| 16 | 1.403 |
| 32 | 1.403 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Las puntuaciones provienen de los pesos en fp32 al final del entrenamiento; los pesos bfloat16 publicados pueden alterar ligeramente algunas selecciones de expertos.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en bfloat16 de 1.611.872.968 parámetros ocupan aproximadamente 3,2 GB; el banco de 4.194.304 × 384 en bfloat16 supone la mayor parte de esa cifra. No se indica cuantización alternativa.
- GPU recomendadas: no disponibles; con ~3,2 GB de pesos cabría en GPU de consumo (por ejemplo, RTX 3090 o RTX 4090), así como en A100 o H100, pero el autor no documenta requisitos de VRAM.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (3,2 GB en bfloat16), aunque no se publica una estimación oficial.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` y código propio del repositorio (`te_chain.py`, `te_chain_eval.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| expert-tokens-4m (este) | Transformer 4 capas + banco de 4,19M de expertos por claves de producto | 1.611.872.968 totales | no disponible | MIT | Hugging Face |
| PEER (Xu Owen He, 2024) | Mixture of A Million Experts | no disponible | no disponible | no disponible | referencia citada por el autor |
| Product-key memory (Lample et al., 2019) | Memoria de claves de producto | no disponible | no disponible | no disponible | referencia citada por el autor |

No hay comparativa cuantitativa publicada frente a modelos densos en la información disponible; el informe del autor indica que se comparan con modelos densos que usan el mismo número de pesos por token, pero los datos no se proporcionan.

## Limitaciones y advertencias

- Proyecto no terminado: los pesos corresponden a la última ejecución completada y pueden cambiar en futuras iteraciones.
- Diferencias de evaluación: las puntuaciones de bits por byte se obtuvieron en fp32; los pesos publicados en bfloat16 pueden provocar diferencias pequeñas al reproducir.
- Solo inglés: el modelo se entrenó y evalúa únicamente en inglés.
- No se declaran adaptaciones para instrucciones, diálogo, código ni matemáticas.
- Contexto de evaluación limitado a ventanas de 1.024 tokens; no se especifica longitud máxima soportada.
- Selección de expertos: de los 4.194.304 expertos del banco, la evaluación final solo empleó 228.918, lo que indica una cobertura parcial.
- Riesgo de alucinación: no se documenta, pero es un modelo de modelado de lenguaje sin ajuste de alineamiento declarado.
- Licencia MIT: permite uso comercial según los términos de la licencia, aunque el componente de datos FineWeb-Edu está bajo ODC-By 1.0 y exige atribución.
- Despliegue atípico: requiere código propio del repositorio para cargar y evaluar el modelo; no es compatible con pipelines estándar listos para usar.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/expert-tokens-4m
- Informe del autor: https://lab.eyupcanakman.com/experts/
- Código y registros: https://github.com/eyupcanakman/ai-ml-lab/tree/main/expert-tokens
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
