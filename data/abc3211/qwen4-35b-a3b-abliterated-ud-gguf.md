# ABC3211/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

ABC3211/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de tipo "dynamic" (UD) de una variante "abliterated" del modelo Qwen4-35B-A3B, un modelo MoE (mixture-of-experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, publicada por el usuario ABC3211 el 29 de diciembre de 2026. El modelo base declarado es unsloth/Qwen4-35B-A3B-GGUF, y la ficha hereda de este la licencia Apache-2.0 y el pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto).

La variante "abliterated" implica una modificacion de los pesos orientada a eliminar la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo no declina peticiones por motivos de seguridad. El autor etiqueta el repositorio con terminos como "uncensored", "red-teaming", "tensor-transplant" y "lora", lo que sugiere que la ablacion se aplico mediante transplante de tensores y posiblemente adaptadores LoRA antes de la cuantizacion.

El interes practico del modelo reside en combinar un MoE de activacion dispersa (3B activos) con cuantizacion dinamica de Unsloth (UD), lo que reduce el coste de inferencia en llama.cpp respecto a una cuantizacion uniforme, y en ofrecer una version sin filtros de rechazo para investigacion en seguridad, red-teaming y evaluacion de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; variante "abliterated" con transplante de tensores y LoRA |
| Parametros totales | 35B (35.000 millones), segun el nombre del modelo; recuento no verificado en la ficha |
| Parametros activos | 3B (3.000 millones) por token, segun el nombre del modelo; recuento no verificado en la ficha |
| Longitud de contexto | no disponible (el tag "long-context" se menciona sin cifra) |
| Tipos de cuantizacion | GGUF dinamica (UD) de Unsloth; la ficha menciona "all 12 tiers" y un LoRA P3, pero no detalla los niveles Q de forma individual |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, orientada a llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos por token, lo que implica un router que selecciona un subconjunto de expertos en cada capa. La variante publicada por ABC3211 aplica una ablacion ("abliteration") sobre los pesos y, segun las etiquetas de la ficha, emplea transplante de tensores y adaptadores LoRA para construir la version sin rechazo. Posteriormente se cuantiza a GGUF con el esquema dinamico (UD) de Unsloth, que asigna distintos niveles de cuantizacion segun la sensibilidad de cada tensor en lugar de aplicar un mismo nivel a todo el modelo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La ficha indica que el pipeline es image-text-to-text, por lo que el modelo base aceptaria entradas de imagen ademas de texto, aunque no se especifica la arquitectura del codificador visual.

## Capacidades

- Generacion de texto y razonamiento, con el tag "reasoning" en la ficha y posible modo de pensamiento mediante etiquetas think (no confirmado en la informacion disponible).
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), aunque no se detalla la resolucion ni el numero de imagenes por prompt.
- Capacidades de codigo y matematicas: estandar en la familia Qwen, pero no confirmadas con benchmarks en la ficha.
- Soporte multilingue limitado a ingles y chino (en, zh); no se declaran otros idiomas.
- Respuestas sin rechazo por motivos de contenido ("uncensored"/"abliterated"), orientado a red-teaming.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio, vision detallada o thinking mode explicito: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas sin filtros de rechazo y probar la robustez de clasificadores de contenido, por su naturaleza "abliterated".
- Investigacion en alineamiento: util para comparar el comportamiento de un modelo abliterated frente al modelo base Qwen4-35B-A3B y medir el impacto de la ablacion en tareas de utilidad y seguridad.
- Inferencia local en hardware limitado: al tratarse de un MoE con 3B activos y cuantizacion GGUF dinamica, se puede ejecutar en llama.cpp con menos VRAM que un modelo denso de 35B.
- Generacion de texto en ingles y chino: traduccion y redaccion bilingue en entornos donde solo se requieren esos dos idiomas.
- Aplicaciones de imagen-texto: descripcion o analisis de imagenes combinado con texto, segun el pipeline declarado, aunque sin datos de calidad.
- Experimentacion con cuantizacion dinamica: el repositorio publica varios niveles ("all 12 tiers"), lo que permite estudiar la degradacion de calidad frente a tamano de archivo.
- Prototipado de chatbots especializados sin restricciones de contenido, siempre que se asuma la responsabilidad legal y etica del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado en la ficha y el tamano del repositorio (338,8 GB) corresponde a todos los niveles de cuantizacion y no a un unico archivo, por lo que no se infiere VRAM a partir de el.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; depende del nivel de cuantizacion elegido, que no se detalla.
- Opciones de despliegue: llama.cpp (formato GGUF y tag llama-cpp); otros motores como vLLM, Ollama o TGI no se mencionan en la ficha.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABC3211/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache-2.0 | Hugging Face, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B A3B | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face, GGUF |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (referenciado en la ficha) | 35B A3B | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Qwen4-35B-A3B sin cuantizar | 35B A3B | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido ablacionado para eliminar los mecanismos de rechazo: puede generar contenido danino, ilegal o inseguro, y no debe desplegarse en produccion sin filtros externos.
- Riesgo de alucinacion no evaluado; no hay benchmarks que lo cuantifiquen.
- La ablacion y el transplante de tensores pueden degradar la calidad en tareas de razonamiento, codigo y matematicas respecto al modelo base; no hay datos que lo midan.
- Cobertura linguistica reducida a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion GGUF dinamica introduce perdida de precision adicional; el nivel elegido afecta a la calidad y no se detallan las diferencias entre los 12 niveles.
- La ficha no verifica el recuento de parametros ni la longitud de contexto; el tag "long-context" no va acompanado de cifra.
- Licencia Apache-2.0 declarada, pero las etiquetas "uncensored" y "red-teaming" implican responsabilidad legal del usuario sobre el uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha fue creada y actualizada el mismo dia: no hay evidencia de uso comunitario ni de validacion independiente.
- La model card original contiene HTML elaborado y enlaces a otros repositorios (SC117) que no se han podido verificar.

## Enlaces

- Hugging Face: https://huggingface.co/ABC3211/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio referenciado en la ficha: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- README en chino referenciado: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
