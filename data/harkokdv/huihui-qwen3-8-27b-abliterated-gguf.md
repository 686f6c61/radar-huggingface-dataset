# harkokdv/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una coleccion de pesos en formato GGUF derivada de Qwen/Qwen3.8-27B, un modelo multimodal de 27.000 millones de parametros con arquitectura hibrida de atencion y contexto nativo de 262.144 tokens ampliable a 1.048.576 mediante escalado YaRN. El repositorio lo publica el usuario harkokdv y reproduce el trabajo del proyecto huihui-ai, que aplica "abliteration" (ablacion de direcciones residuales asociadas a rechazos) para eliminar las negativas del modelo base sin reentrenar.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de modificacion de pesos poco estandarizada (abliteracion selectiva por capas, con parches aplicables sobre cuantizaciones de terceros); por otro, el repositorio agrupa variantes muy heterogeneas, desde BF16 hasta cuantizaciones ternarias de 2 bits y mezclas derivadas de otros modelos, con requisitos de runtime distintos en cada caso. El tamano del repositorio es de 865,3 GB, lo que refleja la acumulacion de todas esas variantes en un unico espacio.

El modelo conserva la licencia Apache 2.0 del base, pero la modificacion de pesos y la ausencia de evaluaciones publicadas obligan a tratarlo como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (tag `hybrid-attention`); detalles exactos de capas y mecanismo no disponibles |
| Parametros totales | 27B (segun el nombre del modelo y el base Qwen/Qwen3.8-27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con escalado YaRN (configuracion de ejemplo con `--rope-scale 4` y `--yarn-orig-ctx 262144`) |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q2_K_L, Q3_K_L, Q4_K_L, Q5_K_L, Q6_K_L, UD-IQ1_S, UD-DW, GSQ-RCO, ternaria (PTQ1 convertida a Q2_K/Q3_K), mezclas IQ2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` para la torre visual |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atencion hibrida, segun la etiqueta `hybrid-attention` de la model card. El repositorio no documenta el numero de capas, cabezas, dimension de embedding ni el mecanismo concreto de atencion hibrida, por lo que esos datos quedan como no disponibles. La model card menciona explicitamente componentes `MTP` (multi-token prediction) y una torre visual, coherentes con el pipeline `image-text-to-text` declarado.

El entrenamiento del base no se describe en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Lo que si se documenta es el proceso de modificacion: la abliteracion se aplica de forma selectiva por capas. En la variante UD se abliteran las capas 17 a 52 (indices base 0), manteniendo las 15 primeras intactas; en las variantes UD-DW, GSQ-RCO, Ternary, Swift y Underdog-Saluki solo se abliteran las capas 22 a 52. Las capas MTP y la torre visual no se modifican en ningun caso. Para las variantes por debajo de Q8_0, los pesos objetivo de la ablacion (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) se convierten a Q8_0 y se renombran con el sufijo `_L`, lo que explica que Q2_K_L pueda ocupar mas que Q3_K o Q4_K. En Q8_0 esos mismos tensores pasan a BF16 y el archivo se renombra a Q8_0_L.

Existe ademas un mecanismo de parcheo (`patch-unsloth`, variante 9) que anade 27 pesos nuevos y permite aplicar la abliteracion sobre las cuantizaciones de unsloth/Qwen3.8-27B-GGUF desde UD-IQ1_S hasta BF16 sin duplicar el almacenamiento. Las variantes ternarias provienen de prism-ml/Ternary-Bonsai-2-27B-gguf y requieren el fork PrismML-Eng/llama.cpp, ya que llama.cpp estandar no ejecuta esos archivos.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla Jinja (`--jinja` en los ejemplos de llama-server).
- Procesamiento de imagen y texto (`image-text-to-text`), mediante el archivo `mmproj` de la torre visual.
- Contexto largo: 262.144 tokens nativos y hasta 1.048.576 con YaRN, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Razonamiento y generacion de codigo: capacidades heredadas del base Qwen3.8-27B, aunque no se documentan evaluaciones que las cuantifiquen en esta version.
- Soporte multilingue: no disponible (no se declaran idiomas en el repositorio).
- Prediccion multi-token (MTP) presente en el base y no modificada por la abliteracion.
- Comportamiento sin rechazos: la abliteracion elimina las negativas del modelo, lo que cambia el perfil de seguridad pero no anade capacidades nuevas.
- Tool calling y uso como agente: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteracion: el repositorio sirve como banco de pruebas para medir el efecto de ablacionar solo las capas 17-52 o 22-52 frente a ablacionar todas, comparando calidad de respuesta entre variantes BF16, Q8_0_L y Q4_K_L sobre el mismo prompt set.
- Despliegue en hardware de consumo con cuantizacion agresiva: las variantes Q2_K_L a Q4_K_L permiten ejecutar un modelo de 27B en GPU con 16-24 GB de VRAM, a costa de perdida de calidad, util para prototipos locales sin acceso a cluster.
- Procesamiento de documentos largos con imagen: la combinacion de contexto de 262.144 tokens y torre visual permite pasar informes escaneados o capturas junto con texto extenso en una sola peticion, usando `mmproj` y `-c 1048576` con YaRN.
- Evaluacion de cuantizaciones ternarias: las variantes derivadas de Ternary-Bonsai-2 permiten comparar precision de un modelo de 27B en 2 bits frente a Q4_K_L, siempre que se compile el fork PrismML-Eng/llama.cpp.
- Generacion de contenido sin filtros de rechazo: escenarios de redaccion creativa o analisis de contenido sensible donde las negativas del modelo base interrumpen la tarea, asumiendo la responsabilidad legal y etica del operador.
- Servidor local compatible con API OpenAI: el ejemplo con `llama-server --port 8080 --host 0.0.0.0` y `--jinja` permite exponer el modelo como endpoint conversacional para integrarlo en clientes existentes.
- Experimentos de mezcla de pesos: las variantes Swift y Underdog-Saluki documentan la mezcla de GGUF de dos modelos distintos para aproximar una ablacion cuando no hay fichero imatrix, util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones cuantitativas entre las variantes de cuantizacion.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 54 GB solo de pesos para 27B en 16 bits, mas cache KV; el ejemplo de la model card usa 2x RTX 6000 Pro con `-ngl 99` y cache K/V en BF16 para 1.048.576 tokens.
- VRAM estimada para Q8_0_L: en torno a 27-30 GB de pesos, mas cache KV; requiere GPU de 40-48 GB o reparto entre dos GPU.
- VRAM estimada para Q4_K_L: aproximadamente 14-16 GB de pesos, viable en RTX 4090 (24 GB) con contexto moderado; el contexto de 1M no cabe en una sola GPU consumer.
- VRAM estimada para Q2_K_L: en torno a 8-10 GB de pesos, aunque la model card advierte que Q2_K_L puede ser mayor que Q3_K y Q4_K por la conversion de tensores a Q8_0, por lo que el ahorro no es monotono.
- GPU recomendadas: 2x RTX 6000 Pro para BF16 con contexto de 1M; A100 80 GB o H100 para Q8_0_L con contexto largo; RTX 4090 o RTX 3090 para Q4_K_L con contexto reducido.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_L o inferiores y contextos por debajo de 32.768 tokens; las variantes ternarias dependen del fork de llama.cpp y de kernels CUDA/Metal especificos.
- Opciones de despliegue: llama.cpp (`llama-server`, con flags `-fa on`, `--rope-scaling yarn`, `--cache-type-k/v bf16`); el repositorio declara compatibilidad con CUDA y Metal; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 (1.048.576 con YaRN) | Apache 2.0 | GGUF en este repo | Abliterado por capas, multimodal, sin benchmarks |
| Qwen/Qwen3.8-27B | 27B | 262.144 | Apache 2.0 | Pesos originales en HF | Modelo base sin modificar; incluye alineamiento de seguridad |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 | Apache 2.0 | GGUF en HF | Repositorio de referencia del que deriva este; misma tecnica |
| unsloth/Qwen3.8-27B-GGUF | 27B | 262.144 | Apache 2.0 | GGUF en HF | Cuantizaciones UD estandar sin abliterar; destino del parche patch-unsloth |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | No disponible | No disponible | GGUF en HF | Variante ternaria de 2 bits; requiere fork de llama.cpp |

La comparativa se limita a variantes del mismo base porque no se dispone de datos de rendimiento que permitan contrastar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La abliteracion es una modificacion cruda de pesos: la propia model card la describe como una implementacion proof-of-concept para eliminar rechazos sin TransformerLens, por lo que puede degradar coherencia, seguir instrucciones y calidad general de forma no medida.
- No hay benchmarks publicados: no existe evidencia cuantitativa de cuanto rendimiento se pierde respecto al base ni de como varian las distintas variantes entre si.
- La ablacion selectiva por capas (17-52 o 22-52) deja las primeras capas intactas; el efecto real sobre el comportamiento de rechazo no esta cuantificado y puede ser parcial.
- Las variantes ternarias no funcionan con llama.cpp estandar: requieren el fork PrismML-Eng/llama.cpp, lo que anade riesgo de mantenimiento y de compatibilidad.
- La cuantizacion no es estandar: los tensores objetivo de la ablacion se elevan a Q8_0 o BF16, de modo que los tamanos de archivo no siguen el orden habitual y Q2_K_L puede superar a Q3_K o Q4_K.
- El parche patch-unsloth debe aplicarse manualmente; no se distribuyen los pesos ya parcheados para todas las variantes.
- Licencia Apache 2.0 permisiva para uso comercial, pero el operador asume la responsabilidad sobre el contenido generado por un modelo sin mecanismos de rechazo.
- Riesgo de alucinacion inherente a un modelo de 27B sin evaluaciones publicadas; no hay datos sobre sesgos ni sobre comportamiento en idiomas distintos del que se asume por el base.
- El repositorio acumula 865,3 GB y mezcla variantes experimentales (Swift, Underdog-Saluki, Ternary) marcadas explicitamente como "test/validation"; conviene no tratarlas como equivalentes a la version BF16.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harkokdv/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de referencia huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Directorio del parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Metodologia de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Modelo GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
