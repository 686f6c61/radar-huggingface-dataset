# kishor1123/docshred-vlm-judge

## Resumen

DocShred VLM judge es un conjunto de adaptadores LoRA entrenados sobre Qwen/Qwen3.5-2B para actuar como juez visual en una tarea muy concreta: decidir si el texto impreso de dos fragmentos de papel troceado continua a traves del corte. No es un modelo autonomo, sino un componente de re-ranking que se aplica sobre los cinco vecinos candidatos propuestos por un modelo de vision (ranker), y existe un adaptador distinto por tipo de destructora de documentos (strip-cut, cross-cut y micro-cut).

Lo desarrolla el usuario kishor1123 y se entrena sobre el dataset DocShred, con codigo, resultados y white paper publicados en GitHub. Su relevancia es especifica: la reconstruccion de documentos troceados es un problema dificil en el que los rankers puramente visuales rinden peor con fragmentos curvados o en cortes cruzados, y este juez añade una señal semantica de continuidad del texto que mejora esos casos marginales. El repo ocupa unos 0,3 GB y esta bajo licencia Apache-2.0.

El modelo base tiene aproximadamente 2B de parametros y, segun los resultados publicados, el juez aporta mejoras medibles en tiras curvadas (de 34,4 a 37,9 de top-1 con blending), aunque en cross-cut y micro-cut la combinacion queda dentro de medio punto del ranker por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen/Qwen3.5-2B; un adaptador por tipo de destructora |
| Parametros totales | No disponible para los adaptadores (repo de 0,3 GB); modelo base Qwen3.5-2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos PEFT safetensors; no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | No disponible (el modelo base Qwen3.5-2B es multilingue; no se detalla en la card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT + safetensors |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA (libreria `peft`) acoplados a Qwen/Qwen3.5-2B, un modelo multimodal de la familia Qwen. La tarea formulada en la card es de juicio par-a-par: al modelo se le muestran dos piezas lado a lado y responde si la impresion continua a traves del corte (respuesta si/no). El pipeline encadena un ranker visual (dinov3_b de docshred-dinov3 para strip-cut y cross-cut; convnextv2_t de docshred-convnextv2 para micro-cut) que propone los cinco vecinos mas proximos, y los adaptadores LoRA actuan como re-ranker sobre esa lista corta.

El entrenamiento se realizo sobre el dataset DocShred, cuyos datos son fragmentos de documentos troceados de forma simulada. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO. Si se publican resultados que implican evaluacion sobre paginas de test simuladas (200 paginas por fila, 7.117 piezas en tiras y 12.000 piezas muestreadas por fila en cross-cut y micro-cut). La card menciona una correccion del 17 de diciembre de 2026 sobre como se reparte el credito en empates entre candidatos.

## Capacidades

- Juicio binario de continuidad de texto entre dos fragmentos de papel troceado colocados lado a lado.
- Re-ranking de una lista corta (top-5) de candidatos generados por un modelo de vision.
- Especializacion por tipo de destructora: un adaptador para strip-cut, otro para cross-cut y otro para micro-cut.
- Trabajo sobre piezas planas y curvadas (`flat` / `curled`), y con orientacion `right` y `below`.
- Operacion integrada en un pipeline de reconstruccion documental junto a un ranker visual.
- Generacion de una puntuacion numerica derivada de la respuesta si/no para combinar con el ranker (blending con parametro alpha calibrado en validacion).
- No soporta, segun la informacion disponible, tool calling, function calling, agentes multi-paso ni modo thinking de forma destacada.

## Casos de uso

- Reconstruccion forense de documentos troceados: el juez re-ordena los cinco candidatos que propone el ranker visual y afina el orden final; es especialmente util en tiras curvadas, donde el ranker cae a 34,4 de top-1 y el blend sube a 37,9.
- Archivado de documentacion fisica destruida: pipelines de digitalizacion que necesitan reconstruir paginas a partir de fragmentos para preservar informacion; el adaptador de micro-cut mantiene el rendimiento en piezas pequenas con blending casi identico al ranker (75,4 frente a 96,5 segun el caso).
- Auditoria de seguridad documental: verificacion de que fragmentos cortados pertenecen al mismo documento mediante una señal semantica de continuidad del texto.
- Investigacion en vision documental: banco de pruebas para estudiar como un modelo linguistico-vision multimodal de 2B puede complementar rankers puramente visuales (DINOv3, ConvNeXtV2).
- Pipelines de digitalizacion con datos de origen controlado: cuando los documentos se han troceado de forma simulada (por ejemplo, para generar conjuntos de evaluacion), el modelo encaja directamente en la evaluacion automatica de reconstrucciones.
- Prototipado academico y TFG/TFM: el repo es ligero (0,3 GB) y usa LoRA, lo que lo hace accesible como ejemplo reproducible de fine-tuning PEFT sobre Qwen3.5-2B en una tarea multimodal concreta.
- Generacion de datasets de evaluacion: el modelo puede servir para etiquetar pares de fragmentos como continuidad valida o invalida y construir benchmarks adicionales de reconstruccion.

## Benchmarks y rendimiento

Top-1 en porcentaje sobre paginas de test (200 paginas por fila). Ranker de 20.000 pasos; columna Blend = ranker + alpha * juez.

| Destructora | Piezas | Lado | Ranker solo | Juez solo | Blend | Alpha |
|---|---|---|---|---|---|---|
| strip | flat | right | 99,7 | 99,2 | 100,0 | 30 |
| strip | curled | right | 34,4 | 27,1 | 37,9 | 30 |
| cross | flat | right | 87,1 | 37,1 | 86,9 | 100 |
| cross | flat | below | 97,7 | 93,0 | 98,2 | 100 |
| cross | curled | right | 52,4 | 22,6 | 52,3 | 100 |
| cross | curled | below | 62,6 | 47,9 | 62,9 | 300 |
| micro | flat | right | 92,2 | 34,4 | 92,1 | 1000 |
| micro | flat | below | 96,3 | 77,6 | 96,5 | 100 |
| micro | curled | right | 76,0 | 28,1 | 76,0 | 1000 |
| micro | curled | below | 75,4 | 47,5 | 75,4 | 300 |

Resumen: el juez aporta mejora en tiras curvadas (34,4 -> 37,9). En cross-cut y micro-cut el blend queda dentro de aproximadamente medio punto del ranker por separado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del modelo base (2B parametros) mas los adaptadores LoRA (repo de 0,3 GB), deberia caber en GPUs consumer con 8-16 GB en fp16/bf16, aunque no se documenta en la card.
- GPU recomendadas: no disponibles de forma oficial. Por tamaño, caben en RTX 3090/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabida en GPU consumer: probable segun tamaño, pero no confirmada en la informacion proporcionada.
- Opciones de despliegue: el autor publica un script `vlm_judge.py` con dependencias torch, torchvision, timm, transformers, peft, safetensors, huggingface_hub, pyarrow, pillow, numpy. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| docshred-vlm-judge (este) | LoRA juez sobre Qwen3.5-2B | adaptadores + base 2B | no disponible | ver tabla de benchmarks | Apache-2.0 | Hugging Face |
| docshred-dinov3 | Ranker visual DINOv3 | no disponible (no detalla en la card) | no disponible | top-1 hasta 99,7 en strip flat | no disponible | Hugging Face (kishor1123) |
| docshred-convnextv2 | Ranker visual ConvNeXtV2 | no disponible | no disponible | top-1 hasta 96,3 en micro flat | no disponible | Hugging Face (kishor1123) |
| Qwen/Qwen3.5-2B | Modelo base generalista | ~2B | no disponible en la info | no aplica a esta tarea | Apache-2.0 | Hugging Face |

No se han identificado otros modelos publicos comparables especificamente para juez de reconstruccion de documentos troceados en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado solo con destrucciones simuladas, no con papel troceado real. El rendimiento puede degradarse en condiciones de escaneo reales (iluminacion, curvatura no controlada, ruido).
- No funciona de forma autonoma: necesita un ranker visual que le proponga los cinco vecinos candidatos. No es un modelo general de reconstruccion.
- Requiere un adaptador distinto por tipo de destructora (strip, cross, micro); no hay un unico adaptador universal.
- En cross-cut y micro-cut el blend apenas mejora al ranker solo (dentro de medio punto); el juez solo no es competitivo en varios casos (37,1 frente a 87,1 en cross flat right).
- El modelo ha sido entrenado en el dataset DocShred, por lo que su dominio es estrecho; no se debe esperar transferencia fuera de esa tarea.
- La informacion disponible no detalla sesgos conocidos del modelo base Qwen3.5-2B en este uso.
- No se han detectado restricciones de licencia para uso comercial: Apache-2.0, igual que el base Qwen3.5-2B.
- El framework de evaluacion cambio recientemente (correccion del 17 de diciembre de 2026 sobre empates y creditos); conviene usar la version actual de `vlm_judge.py` para reproducir la tabla.
- No se ofrece informacion sobre cuantizacion, por lo que la integracion en entornos con poca VRAM no esta documentada.

## Enlaces

- [Hugging Face - docshred-vlm-judge](https://huggingface.co/kishor1123/docshred-vlm-judge)
- [Hugging Face - docshred-dinov3](https://huggingface.co/kishor1123/docshred-dinov3)
- [Hugging Face - docshred-convnextv2](https://huggingface.co/kishor1123/docshred-convnextv2)
- [Dataset DocShred](https://huggingface.co/datasets/kishor1123/DocShred)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [GitHub - github.com/kishordgupta/docshred](https://github.com/kishordgupta/docshred) (codigo, resultados y white paper)
