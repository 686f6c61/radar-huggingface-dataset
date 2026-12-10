# aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf

## Resumen

GEMMA4-26b-mxfp4-IT-AB-QD.gguf es una compilación GGUF personalizada del modelo google/gemma-4-26B-A4B-it, un transformer de tipo Mixture-of-Experts con 25.233.142.046 parámetros totales (aproximadamente 25,2B) que activa entre 3,8B y 4B parámetros por token. La publica el usuario aangarita (con el empaquetado atribuido en la model card a "eloperadorcosmico") bajo licencia Apache 2.0, y deriva del checkpoint instruct oficial de Google.

La variante aplica tres transformaciones sobre el modelo base: eliminación de los proyectores multimodales de visión y audio para dejarlo como modelo exclusivamente de texto, "abliteration" mediante proyección de activaciones para neutralizar las direcciones de rechazo, y una cuantización dinámica híbrida que conserva atención, router y embeddings en Q8_0/BF16 mientras comprime los expertos feed-forward a MXFP4 (FP4 con microscaling). El objetivo declarado es permitir la rotación dinámica de expertos en llama.cpp, de modo que un MoE de 26B pueda ejecutarse en GPU de consumo de 6 a 16 GB de VRAM apoyándose en la RAM del sistema.

El modelo resulta relevante para desarrolladores que quieran experimentar con inferencia MoE de gran tamaño en hardware modesto, sacrificando las capacidades multimodales del original y los filtros de seguridad alineados. No se han publicado resultados de benchmarks ni datos de rendimiento medidos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4 26B-A4B), solo texto |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2B) |
| Parametros activos | 3,8B-4B por token (variante A4B) |
| Longitud de contexto | no disponible en la informacion (los ejemplos de la model card usan 16.384 y 32.768 tokens) |
| Tipos de cuantizacion | Dinamica hibrida: expertos FFN en MXFP4; atencion, router y embeddings en Q8_0/BF16 |
| Idiomas soportados | Espanol e ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de aproximadamente 14,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Gemma 4, con 25,2B parametros totales y un regimen de activacion de aproximadamente 4B parametros por token. Esta compilacion elimina los tensores de vision y audio (mmproj), por lo que el modelo resultante procesa unicamente texto. La cuantizacion es selectiva: las capas de atencion (attn_q, attn_k, attn_v, attn_output), el router y los embeddings se mantienen en Q8_0 o BF16 para preservar la estabilidad del enrutamiento y evitar deriva semantica en contextos largos, mientras que los bloques de expertos feed-forward (ffn_*_exps) se comprimen a MXFP4, formato de 4 bits con microscaling.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. La innovacion destacable de esta variante es el diseno para rotacion de expertos: los expertos MXFP4 pueden residir en RAM y transferirse a la GPU segun se activan en cada token, lo que reduce el requisito de VRAM a costa de ancho de banda PCIe y latencia. La model card menciona tambien un proceso de abliteration mediante proyeccion ortogonal de activaciones, sin detallar el conjunto de datos de direcciones de rechazo utilizado.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con soporte de dialogos multi-turno.
- Razonamiento multi-paso y redaccion, que la model card afirma preservados tras la abliteration.
- Generacion y analisis de codigo, segun la descripcion de uso del autor.
- Analisis de contexto largo, con ejemplos de configuracion a 16.384 y 32.768 tokens.
- Sin capacidades de vision ni audio: los proyectores multimodales han sido eliminados.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Inferencia de un MoE de 26B en GPU de consumo: con la configuracion de rotacion de expertos (-ot "\.ffn_.*_exps\.=CPU"), el modelo mantiene atencion y router en VRAM y descarga los expertos desde RAM, lo que permite ejecutarlo en tarjetas de 6 a 16 GB. Es adecuado para laboratorios y desarrolladores que quieran evaluar modelos de gran escala sin hardware de datacenter.
- Servidor de chat local en espanol: desplegado con llama-server en modo hibrido (primeras capas de expertos en GPU), puede atender conversaciones multi-turno en espanol e ingles con contexto de hasta 32.768 tokens, util para prototipos de asistentes internos.
- Generacion y revision de codigo en local: el modelo hereda las capacidades de codigo del base Gemma 4 instruct; con llama-cli o llama-server puede integrarse en flujos de trabajo de desarrollo sin enviar codigo a servicios externos.
- Analisis de documentos largos: la ventana de contexto configurable (16k-32k en los ejemplos) permite resumir o extraer informacion de contratos, informes o documentacion tecnica en espanol.
- Experimentacion en investigacion sobre alineacion y abliteration: al ser una variante abliterada, sirve para estudiar el comportamiento de modelos sin direcciones de rechazo, comparando respuestas frente al checkpoint original de Google.
- Evaluacion de cuantizacion MXFP4: el empaquetado hibrido (expertos en FP4, tronco en Q8_0/BF16) es un banco de pruebas para medir la perdida de calidad y el ahorro de memoria de la cuantizacion por bloques en arquitecturas MoE.
- Despliegue en entornos con RAM abundante y GPU modesta: estaciones de trabajo con 32-64 GB de RAM y una GPU de 8-12 GB pueden servir modelos de 26B con latencia aceptable para uso interactivo no critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa aproximadamente 14,7 GB. En modo rotacion de expertos, la model card indica un minimo de 6 GB de VRAM mas RAM del sistema; en modo hibrido parcial, 12-16 GB; la carga completa en GPU requiere 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para carga completa; RTX 3060/4060 Ti (8-16 GB) para los modos con offloading de expertos.
- Cabe en GPU de consumo: si, en tarjetas de 6-16 GB con rotacion de expertos y suficiente RAM del sistema; tambien en 24 GB con carga completa.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con soporte de Flash Attention (-fa) y descarga selectiva de tensores por expresion regular (-ot). Otros motores compatibles con GGUF: no disponible en la informacion.
- Latencia y throughput: no disponibles en la informacion. El rendimiento dependera del ancho de banda PCIe y de la RAM al rotar expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GEMMA4-26b-mxfp4-IT-AB-QD (esta ficha) | 25,2B | 3,8B-4B | no disponible | Apache 2.0 | GGUF (MXFP4 + Q8_0/BF16) |
| google/gemma-4-26B-A4B-it (base) | 25,2B | 3,8B-4B | no disponible | Apache 2.0 | safetensors |
| Otras variantes abliteradas de Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no puede completarse con la informacion disponible; el unico contraste documentado es frente al checkpoint base, del que esta variante se diferencia por la eliminacion de modalidades, la abliteration y la cuantizacion dinamica.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo alineado; puede producir contenido que el modelo original rechazaria, con implicaciones de seguridad y cumplimiento normativo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de esta variante; la cuantizacion MXFP4 de los expertos puede introducir degradacion adicional no medida.
- La eliminacion de vision y audio impide cualquier tarea multimodal que el modelo base si soporta.
- Idiomas: solo espanol e ingles segun la model card; el rendimiento en otras lenguas no esta documentado.
- La longitud de contexto real no esta especificada; los valores de 16.384 y 32.768 tokens son ejemplos de configuracion, no limites verificados.
- El rendimiento depende criticamente del ancho de banda PCIe y de la RAM del sistema al rotar expertos; la latencia puede ser alta en configuraciones con poca VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el publicador es un tercero no oficial; conviene verificar la procedencia de los pesos y las condiciones del modelo base de Google antes de un despliegue en produccion.
- La fecha de creacion del repositorio (2026-12-07) y la ausencia de likes o documentacion de evaluacion sugieren un artefacto experimental sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
