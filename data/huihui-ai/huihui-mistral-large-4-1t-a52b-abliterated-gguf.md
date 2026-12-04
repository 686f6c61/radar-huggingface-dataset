# huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF

## Resumen

Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF es una version "abliterated" (sin censura, con los mecanismos de rechazo suprimidos mediante ablacion de direcciones en el espacio de activaciones) del modelo Mistral-Large-4-1T-A52B de Mistral AI, publicada por el colectivo huihui-ai. El modelo base es un Mixture of Experts de gran escala (segun la nomenclatura, 1T parametros totales y 52B activos por token); esta distribucion se ofrece exclusivamente en formato GGUF, cuantizada para inferencia con llama.cpp.

La ablacion se realizo integramente sobre el propio fichero GGUF usando la herramienta cvector-generator de llama.cpp, sin pasar por Transformers. Esto es relevante porque permite aplicar la tecnica de abliteration directamente sobre pesos ya cuantizados, algo poco habitual, y porque huihui-ai publica parches para reaprovechar las cuantizaciones de unsloth (UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q3_K_XL) en lugar de redistribuir decenas de gigabytes adicionales.

El modelo resulta relevante para quienes necesitan un LLM de gran capacidad sin filtros de seguridad en entornos controlados de investigacion (red teaming, evaluacion de sesgos, generacion de datos sinteticos sin restricciones, estudios de alineacion). La licencia declarada es MIT, lo que facilita su uso y redistribucion, aunque el autor advierte explicitamente contra su uso en produccion o en aplicaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun nomenclatura del modelo base (no confirmado en detalle en la informacion disponible) |
| Parametros totales | 1T (segun nombre del modelo base); el campo safetensors del repo indica 6.455.033.856, dato no coherente con el nombre y probablemente correspondiente a un shard |
| Parametros activos | 52B (segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de ejecucion con `-c 262144` de la model card) |
| Tipos de cuantizacion | GGUF: UD-IQ1_M, UD-IQ1_S, UD-IQ2_XXS, UD-IQ3_XXS, UD-Q2_K_XL, UD-Q3_K_XL (y variantes derivadas via parche) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl (39 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado, multiplataforma para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Mistral-Large-4-1T-A52B es un Mixture of Experts de escala muy grande (1T parametros totales, 52B activos), aunque la model card de esta distribucion no detalla la arquitectura interna (numero de expertos, capas, atencion, etc.). La informacion disponible no incluye datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

La innovacion tecnica de esta ficha es el proceso de abliteration: huihui-ai calcula una direccion de rechazo (refusal direction) en el espacio de activaciones y la resta de los pesos que contribuyen a esa direccion, empleando la herramienta cvector-generator de llama.cpp. El proceso se ejecuta directamente sobre el GGUF cuantizado, sin Transformers. Ademas, el autor publica un parche (patch-unsloth-Q3) que sustituye unicamente los pesos ablacionados por pesos Q3_K, de modo que el tamano final del modelo parcheado difiere del original; esto permite reaprovechar las cuantizaciones de unsloth sin descargar un modelo completo nuevo.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral-Large-4-1T-A52B.
- Capacidad multilingue amplia (39 idiomas declarados, incluyendo espanol, catalan no listado, euskera no listado, gallego no listado; si estan ga, cy no, etc.).
- Generacion sin filtros de seguridad: el modelo no aplica rechazo por defecto ante peticiones sensibles o controvertidas.
- Inferencia local y offline mediante llama.cpp, con soporte de contexto largo (hasta 262.144 tokens en el ejemplo de la model card).
- Compatibilidad con el ecosistema llama.cpp (llama-cli, llama-server, y potencialmente wrappers como Ollama si se importa el GGUF).
- No se confirma en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo thinking; estas capacidades dependerian del modelo base y no se documentan aqui.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas sin rechazo para auditar la robustez de filtros y clasificadores propios, al no bloquear peticiones que un modelo alineado rechazaria.
- Investigacion en alineacion y sesgos: util para estudiar como la ablacion de la direccion de rechazo afecta a la calidad, coherencia y sesgos del modelo, comparando contra el modelo base original.
- Generacion de datos sinteticos sin restricciones: para entrenar o aumentar datasets en dominios donde el modelo base rechazaria contenido (ficcion adulta, escenarios de conflicto, dialogos adversarios), siempre en entornos controlados.
- Analisis de contenido sensible en entornos cerrados: clasificacion y resumen de textos que contienen lenguaje ofensivo o temas delicados, donde un modelo censurado tenderia a rechazar la tarea.
- Experimentacion con cuantizaciones extremas: las variantes UD-IQ1/IQ2 permiten probar el limite de calidad de un MoE de gran escala en hardware limitado, midiendo degradacion frente a Q3/Q4.
- Despliegue local de contexto largo: con 262.144 tokens de ventana y llama.cpp, util para resumir o analizar documentos extensos en una maquina propia, sin dependencia de API.
- Investigacion linguistica multilingue: cobertura de 39 idiomas para estudios comparativos de comportamiento entre lenguas con y sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 380,4 GB; las cuantizaciones individuales varian. UD-IQ1_M/IQ1_S son las mas pequenas (orden de cientos de GB para 1T parametros; no se detalla el tamano exacto por fichero en la informacion disponible). Las variantes Q2_K_XL y Q3_K_XL requieren mas espacio.
- GPU recomendadas: no disponibles en la informacion; por el tamano del modelo, se requiere configuracion multi-GPU o uso de RAM del sistema con offloading en llama.cpp.
- No cabe en una GPU de consumo individual (RTX 4090, 24 GB) en ninguna cuantizacion completa; requeriria offloading a RAM o configuraciones multi-GPU de gran capacidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte oficial segun la model card; Ollama podria importar el GGUF manualmente, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF | 1T totales / 52B activos | 262.144 | MIT | GGUF | Sin censura, abliterated |
| mistralai/Mistral-Large-4-1T-A52B | 1T totales / 52B activos | no disponible | no disponible | safetensors | Modelo base original, alineado |
| unsloth/Mistral-Large-4-1T-A52B | 1T totales / 52B activos | no disponible | no disponible | GGUF (UD-*) | Cuantizaciones de referencia usadas como base para los parches |

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es apto para audiencias publicas, menores ni aplicaciones que exijan alta seguridad.
- El autor recomienda uso exclusivo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Riesgo elevado de alucinacion y de contenido danino sin garantias por defecto; se recomienda monitorizacion en tiempo real y revision manual.
- La licencia MIT se declara en la model card, pero el modelo base puede tener condiciones adicionales no detalladas; verificar antes de uso comercial.
- Los datos de parametros del campo safetensors (6.455.033.856) no coinciden con el nombre del modelo (1T), lo que sugiere un error de metadatos o un shard parcial; no tomar ese dato como definitivo.
- El parche patch-unsloth-Q3 cambia el tamano de los pesos ablacionados respecto al original; hay que aplicar el parche manualmente y verificar la integridad.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no asumirlas sin validacion.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Mistral-Large-4-1T-A52B
- Herramienta cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- README del parche: https://huggingface.co/huihui-ai/Huihui-Mistral-Large-4-1T-A52B-abliterated-GGUF/blob/main/patch-unsloth/README-patch-unsloth.md
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
- Ollama (huihui_ai): https://ollama.com/huihui_ai
- Ko-fi: https://ko-fi.com/huihuiai
