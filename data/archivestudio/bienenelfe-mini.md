# ArchiveStudio/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Aleph Alpha Research GmbH, pensado como el miembro mas pequeno de la familia Bienenelfe de modelos bilingues aleman-ingles. Cuenta con 11.900 millones de parametros totales pero solo 645 millones activos por token, lo que lo convierte en una opcion viable para investigacion academica con presupuestos de computo limitados. Es el unico modelo de la familia que puede entrenarse, afinarse y sondearse en hardware asequible.

El modelo se preentrena desde cero con la receta de Bienenelfe 1 a una anchura reducida (factor de ~2,5) y se postentrena con una version actualizada de la receta de Bienenelfe 1.1 a escala reducida. Incorpora modo de razonamiento y soporte de tool calling, con una longitud de contexto nativa de 262.144 tokens ampliable hasta 1.048.576. Su licencia Apache 2.0 facilita su uso en investigacion.

Es relevante ahora porque existen pocos modelos MoE abiertos que quepan en presupuestos academicos, y Bienenelfe-Mini traslada la arquitectura de un modelo Bienenelfe completo a un tamano donde el entrenamiento y la experimentacion con modelos dispersos resultan practicos. El autor advierte explicitamente que no esta pensado para integracion en sistemas de IA, uso en produccion ni despliegue de ningun tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 50 capas MoE, 384 expertos enrutados, 6 seleccionados por token, 1 experto compartido, atencion con ventana deslizante 4:1 frente a atencion completa, entrenado con Muon |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 645.767.424 (0,65B) por token |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576 tokens; se recomienda ≤262.144 para tareas complejas |
| Tipos de cuantizacion | FP8 (checkpoint principal), BF16 (ramas de checkpoints intermedios y version final en BF16); GGUF disponible en repo aparte |
| Idiomas soportados | Aleman e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 y BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Bienenelfe-Mini es un transformer con 50 capas MoE que emplea 384 expertos enrutados con 6 seleccionados por token y 1 experto compartido, junto con un esquema de atencion que combina ventana deslizante y atencion completa en proporcion 4:1. Se entrena con el optimizador Muon. La arquitectura replica la de Bienenelfe 1 a una anchura reducida en un factor de ~2,5, con tasa de aprendizaje y tamano de lote ajustados.

El preentrenamiento parte desde cero con 10 billones de tokens, seguido de 2 billones adicionales de mid-training y 100.000 millones de tokens de contexto largo. El postentrenamiento combina SFT con datos bilingues filtrados (open source y sinteticos) y RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total de todas las fases de entrenamiento asciende a 5,05×10²² FLOPs; incluyendo la generacion de datos sinteticos, la cifra total alcanza 1,85×10²³ FLOPs. El checkpoint principal corresponde al paso 2.000 de RL desde Bienenelfe-Mini SFT, en FP8, y se ofrecen ramas BF16 de checkpoints intermedios cada 500 pasos, incluida una variante con destilacion on-policy desde Bienenelfe 1.1.

## Capacidades

- Generacion de texto y conversacion en aleman e ingles.
- Modo de razonamiento (reasoning mode) activable.
- Razonamiento multi-paso y descomposicion de problemas.
- Tool calling / function calling.
- Uso agentico con entornos multi-paso.
- Generacion de codigo.
- Recuperacion aumentada (RAG) gracias a su ventana de contexto larga.
- Asistencia bilingue aleman-ingles.
- Capacidad de contexto largo hasta 1.048.576 tokens (recomendado ≤262.144 para tareas complejas).

## Casos de uso

- Investigacion academica sobre modelos MoE: Bienenelfe-Mini permite entrenar, afinar y sondear un modelo disperso con 0,65B de parametros activos, lo que lo hace viable en presupuestos de computo universitarios.
- Experimentos de razonamiento multi-paso: su modo de razonamiento y su receta de RL orientada a reasoning lo hacen adecuado para estudiar cadenas de razonamiento y destilacion.
- Investigacion en tool calling y agentes: el modelo soporta function calling y entornos agenticos, util para estudiar planificacion y uso de herramientas en modelos pequenos.
- Evaluacion de RAG con contexto largo: con 262.144 tokens nativos (y hasta 1.048.576) se pueden montar experimentos de recuperacion sobre documentos extensos.
- Estudio de capacidades bilingues aleman-ingles: permite analizar transferencia y rendimiento en ambos idiomas en un modelo de escala reducida.
- Generacion de codigo como proxy de investigacion: util para comparar recetas de postentrenamiento en tareas de programacion sin el coste de un modelo frontier.
- Fine-tuning y probing de representaciones: al ser un MoE pequeno con checkpoints intermedios en BF16, facilita estudiar la evolucion del entrenamiento y el enrutamiento de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en FP8: ~12,2 GB; requiere 1 GPU con soporte nativo de FP8 (por ejemplo, H100 o B200).
- Pesos en BF16: ~23,8 GB; requiere 1 GPU A100.
- En GPUs sin soporte FP8 (como A100) debe usarse la revision `rl-step2000-bf16`.
- Cabe en GPUs de consumo con suficiente VRAM para BF16 (23,8 GB) o mediante cuantizacion GGUF en GPUs con menos memoria.
- Despliegue mediante vLLM con el plugin `aleph-alpha-inference` (paquete `aleph-alpha-inference>=3`) o la imagen de contenedor `ghcr.io/aleph-alpha/aleph-alpha-inference`.
- El repositorio incluye un GGUF en un repositorio separado para despliegue con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini | 11,9B | 0,65B | 262.144 (hasta 1.048.576) | Apache 2.0 | Hugging Face, GGUF |
| Bienenelfe 1.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (Aleph Alpha) |
| Bienenelfe-Mini Base | 11,9B | 0,65B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no esta pensado para integracion en sistemas de IA, uso en produccion ni ninguna forma de despliegue.
- No es un sustituto de Bienenelfe 1.1; es un MoE pequeno bien entrenado, sin aspiraciones de frontier.
- Solo soporta aleman e ingles; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Aunque la licencia es Apache 2.0, el autor restringe el uso a investigacion y experimentacion.
- Requiere el paquete `aleph-alpha-inference` y un plugin especifico de vLLM, lo que anade dependencias de despliegue.
- El contexto maximo de 1.048.576 tokens puede degradar el rendimiento en tareas complejas; se recomienda no superar 262.144.
- Fecha de corte de conocimiento implicito: 18 de junio de 2026 (EN y DE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/Bienenelfe-Mini
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-Base
- Modelo SFT: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-SFT
- GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini-GGUF
- Bienenelfe 1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Bienenelfe 1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog: https://aleph-alpha.com/en/blog/bienenelfe-mini/
- Informe tecnico: https://aleph-alpha.com/downloads/bienenelfe_mini_-_tech_report.pdf
- Repositorio de inferencia: https://github.com/Aleph-Alpha/aleph-alpha-inference
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini/blob/main/RESPONSIBLE_USE.md
- Codigo de practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
