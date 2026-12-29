# curia007/uslottery-qwen3

## Resumen

US Lottery Qwen3 es un paquete de metadatos y artefactos para ajustar mediante LoRA (con MLX) el modelo base `mlx-community/Qwen3-4B` a la generación de boletos de lotería de Estados Unidos en formato JSON legal. Lo publica el usuario `curia007` en Hugging Face y su repositorio ocupa aproximadamente 0,2 GB, lo que refleja que no incluye los pesos del modelo base de 4.000 millones de parámetros, sino únicamente la configuración, las gramáticas GBNF por juego y, tras el entrenamiento, el adaptador LoRA resultante.

El proyecto se orienta a ejecución local en Apple Silicon mediante `mlx-lm`: permite exportar configuraciones, entrenar un adaptador con ejemplos SFT cronológicos construidos a partir de sorteos históricos y generar boletos validados contra las reglas de cada juego. La model card advierte explícitamente de que los sorteos de lotería son aleatorios y que el modelo no puede predecir números ganadores ni mejorar las probabilidades; las sugerencias son solo para entretenimiento.

Su relevancia es limitada pero ilustrativa como ejemplo de ajuste pequeño sobre un Qwen3-4B con decodificación restringida por gramática para forzar salidas estructuradas. No es un checkpoint causal-LM autónomo de Transformers: el `AutoConfig` personalizado y la dependencia de `mlx-lm` lo convierten en un artefacto específico de un flujo de trabajo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-4B (transformer denso); el repositorio contiene metadatos y gramáticas GBNF, no los pesos base |
| Parametros totales | No disponible (modelo base: 4B; el repositorio pesa 0,2 GB y no incluye los pesos base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (depende de `mlx-community/Qwen3-4B` y de MLX) |
| Idiomas soportados | No disponibles (la ficha de HF indica "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX LoRA (se genera localmente tras el entrenamiento) y gramáticas GBNF; los pesos base no se incluyen |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-4B`, un transformer denso de 4.000 millones de parámetros de la familia Qwen3, y le aplica un ajuste supervisado mediante LoRA en MLX. El repositorio no contiene los pesos base ni el adaptador entrenado por defecto: incluye metadatos de Hugging Face, configuración personalizada (`AutoConfig`) y gramáticas GBNF por juego que describen la estructura legal de cada boleto.

El entrenamiento se realiza con `python main.py model --train`, que construye ejemplos SFT cronológicos emparejando el contexto histórico con el siguiente sorteo observado en la secuencia JSONL. Requiere `mlx-lm[train]` y suficiente memoria unificada en Apple Silicon; la descarga inicial del modelo base ocupa varios gigabytes. La generación (`--generate --game powerball`) produce un boleto JSON que se valida contra las reglas del juego seleccionado. Dado que `mlx-lm` no aplica GBNF durante la decodificación, la salida se comprueba a posteriori y se rechaza si es inválida.

## Capacidades

- Generación de texto estructurado en JSON para boletos de lotería de juegos estadounidenses (por ejemplo, Powerball).
- Decodificación restringida mediante gramáticas GBNF por juego, utilizables en runtimes compatibles que sí apliquen restricciones durante la generación.
- Validación de la salida generada contra las reglas del juego seleccionado cuando se usa `mlx-lm`.
- Ajuste mediante LoRA sobre Qwen3-4B con ejemplos SFT cronológicos construidos a partir de sorteos históricos.
- Ejecución local en Apple Silicon con `mlx-lm`.
- Capacidades generales de Qwen3-4B (razonamiento, código, multilingüe) no documentadas ni verificadas en esta model card.

## Casos de uso

- Generación de boletos JSON válidos para juegos de lotería: el modelo produce tickets en formato JSON que se validan contra la gramática GBNF del juego elegido, útil para simuladores o demostraciones de decodificación restringida.
- Prototipado de decodificación con gramáticas en runtimes compatibles: las gramáticas GBNF pueden reutilizarse en otros motores para forzar salidas estructuradas sin depender del ajuste LoRA.
- Ejemplo educativo de flujo LoRA con MLX: sirve como plantilla reproducible para construir un adaptador SFT sobre Qwen3-4B en Apple Silicon con datos propios en JSONL.
- Aplicaciones de entretenimiento y simulación de sorteos: genera combinaciones con formato legal para juegos de prueba, sin valor predictivo.
- Integración en pipelines de CI de validación de salidas estructuradas: el patrón de generación más validación contra reglas del juego sirve para comprobar que un modelo emite JSON conforme a un esquema.
- Análisis de reglas de juegos: la exportación de configuraciones y gramáticas permite inspeccionar la estructura de ticket inferida para juegos menos comunes, que la model card recomienda contrastar con las reglas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecución en Apple Silicon con memoria unificada: el flujo está diseñado para `mlx-lm`; el tamaño real en memoria depende del modelo base Qwen3-4B (varios gigabytes en la descarga inicial) y de la cuantización elegida para el base.
- GPU recomendadas: Apple Silicon (series M) con memoria unificada suficiente; no se documentan GPU NVIDIA/AMD para este flujo, aunque el modelo base Qwen3-4B podría usarse fuera de MLX con otras herramientas.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no se especifica VRAM concreta ni cuantización.
- Opciones de despliegue: `mlx-lm` en Apple Silicon; las gramáticas GBNF son reutilizables en runtimes compatibles con decodificación restringida; vLLM, llama.cpp, Ollama o TGI no están documentados para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curia007/uslottery-qwen3 | LoRA sobre 4B | No disponible | Boletos de lotería JSON con GBNF (MLX) | Apache 2.0 | Repositorio de 0,2 GB; sin pesos base ni adaptador incluidos por defecto |
| mlx-community/Qwen3-4B | 4B | No disponible en la información | Base generalista para MLX | Apache 2.0 | Pesos base descargables por separado |
| Qwen3-4B (original) | 4B | No disponible en la información | Base generalista | Apache 2.0 | Disponible en Hugging Face |

No se han identificado en la información disponible otros paquetes comparables de ajuste LoRA para lotería con decodificación restringida por gramática.

## Limitaciones y advertencias

- Los sorteos de lotería son aleatorios: el modelo no puede predecir números ganadores ni mejorar las probabilidades; las sugerencias son solo para entretenimiento.
- El repositorio no es un checkpoint causal-LM autónomo de Transformers: el `AutoConfig` personalizado depende de `mlx-lm` y de Apple Silicon.
- Los pesos base de Qwen3-4B no se incluyen; deben descargarse por separado (varios gigabytes).
- El adaptador LoRA y el conjunto de datos generado son artefactos locales y no se confirman por defecto en el repositorio.
- `mlx-lm` no aplica GBNF durante la decodificación: la salida se valida a posteriori y se rechaza si es inválida, lo que puede reducir la tasa de éxito.
- Las reglas inferidas para juegos menos comunes proceden de registros recientes y deben contrastarse con las reglas oficiales.
- Licencia Apache 2.0: permite uso comercial, siempre que se cumplan las condiciones de la licencia.
- No hay datos de benchmarks, idiomas soportados ni longitudes de contexto específicas en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curia007/uslottery-qwen3
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
