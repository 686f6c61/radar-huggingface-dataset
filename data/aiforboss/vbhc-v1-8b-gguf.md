# AIforBoss/vbhc-v1-8b-gguf

## Resumen

`vbhc-v1-8b-gguf` es un adaptador LoRA en formato GGUF derivado de `Qwen/Qwen3-8B`, orientado a la redaccion de documentos administrativos en vietnamita (van ban hanh chinh). Lo publica el usuario AIforBoss como conversion del adaptador original en formato MLX de `nclam/vbhc-v1-8b`, atribuido a Nguyen Canh Lam bajo licencia Apache 2.0.

No es un modelo completo, sino un adaptador que debe cargarse junto a los pesos base `Qwen3-8B` en cuantizacion Q4_K_M mediante `llama-server --lora`. El repositorio incluye ademas codigo y datos de consulta de la utilidad "Van ban hanh chinh" de AI for Boss (rama `aifb` de `github.com/LucDinhLe/vbhc-aifb`), con codigo bajo Apache 2.0 y datos bajo CC BY 4.0.

Su relevancia es acotada: se trata de una especializacion de nicho (redaccion administrativa legal en vietnamita) con cero descargas y cero likes en el momento de la consulta, y con documentacion tecnica muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-8B (transformer decoder-only, segun modelo base) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF; el autor indica uso conjunto con `Qwen3-8B-Q4_K_M.gguf` |
| Idiomas soportados | Vietnamita (tag `vietnamese`); resto no disponible |
| Licencia | Apache 2.0 (codigo); datos CC BY 4.0 |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA convertido a GGUF, pensado para inyectarse sobre `Qwen/Qwen3-8B`. La model card no detalla la arquitectura interna del adaptador (rango, modulos objetivo, alpha) ni los hiperparametros de entrenamiento.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El unico dato de procedencia es que deriva de la version MLX `nclam/vbhc-v1-8b` de Nguyen Canh Lam y que el repositorio incorpora codigo y datos de consulta de la utilidad de AI for Boss para documentos administrativos vietnamitas.

## Capacidades

- Generacion de texto especializada en redaccion de documentos administrativos en vietnamita (van ban hanh chinh).
- Herencia de las capacidades del modelo base Qwen3-8B (razonamiento, codigo, matematicas, multilingue), aunque el adaptador puede alterar su comportamiento.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo se declara vietnamita; el modelo base Qwen3-8B soporta multiples idiomas, pero el adaptador esta orientado al vietnamita.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada; Qwen3-8B incorpora modo thinking, pero no se confirma su comportamiento tras el LoRA.

## Casos de uso

- Redaccion de documentos administrativos vietnamitas: el adaptador esta entrenado para generar borradores de van ban hanh chinh (notificaciones, decisiones, informes) con terminologia y estructura propias de la administracion vietnamita.
- Asistencia a funcionarios publicos: integrado en una herramienta de escritorio o web que ayude a redactar y revisar documentos oficiales, aprovechando el codigo y los datos de consulta incluidos en el repositorio.
- Consulta de normativa: el repositorio incluye datos de consulta de la utilidad "Van ban hanh chinh", que pueden usarse para recuperar referencias legales antes de redactar.
- Prototipado local en equipos con recursos limitados: al ser un LoRA en GGUF sobre Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU de datacenter mediante `llama.cpp` o `llama-server`.
- Pipeline de generacion de plantillas: usar el adaptador para completar plantillas de documentos con campos variables, combinado con reglas de validacion en el codigo de la utilidad.
- Investigacion sobre adaptacion de bajo rango en dominios legales: sirve como ejemplo reproducible de conversion MLX a GGUF de un LoRA especializado en vietnamita.
- Traduccion o reformulacion de textos administrativos: puede emplearse para reescribir borradores en registro formal administrativo vietnamita, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen3-8B en Q4_K_M (aproximadamente 5-6 GB de pesos, mas overhead de contexto y del adaptador LoRA).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente si, en GPUs con al menos 8 GB de VRAM para Q4_K_M, aunque no se confirma en la documentacion.
- Opciones de despliegue: `llama-server --lora` con `Qwen3-8B-Q4_K_M.gguf` (metodo indicado por el autor); otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vbhc-v1-8b-gguf (este) | Adaptador LoRA sobre Qwen3-8B | No disponible | Sin benchmarks publicados | Apache 2.0 (codigo), CC BY 4.0 (datos) | Hugging Face, 0 descargas |
| nclam/vbhc-v1-8b | Adaptador LoRA sobre Qwen3-8B (MLX) | No disponible | No disponible | Apache 2.0 | Hugging Face (origen del adaptador) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face |
| Modelos legales vietnamitas especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado sobre documentos administrativos vietnamitas, puede reflejar sesgos del corpus legal y administrativo de origen.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; en dominio legal y administrativo es especialmente critico y requiere revision humana.
- Limitaciones de contexto o idioma: solo se declara vietnamita; la longitud de contexto no se especifica y depende del modelo base.
- Restricciones de licencia: codigo bajo Apache 2.0 y datos bajo CC BY 4.0; el uso comercial de los datos exige atribucion. El adaptador deriva de `nclam/vbhc-v1-8b` (Apache 2.0), por lo que debe conservarse la atribucion.
- Caveats para produccion: el artefacto es un adaptador LoRA, no un modelo autonomo; requiere cargar `Qwen3-8B-Q4_K_M.gguf` y usar `llama-server --lora`. La documentacion tecnica es minima (sin hiperparametros del LoRA, sin datos de entrenamiento, sin benchmarks) y el repositorio no tiene descargas ni validacion de la comunidad.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/AIforBoss/vbhc-v1-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador original (MLX): https://huggingface.co/nclam/vbhc-v1-8b
- Repositorio del autor (rama `aifb`): https://github.com/LucDinhLe/vbhc-aifb
- Aviso de licencias del repositorio: `giay-phep/NOTICE.md` (ruta indicada en la model card)
