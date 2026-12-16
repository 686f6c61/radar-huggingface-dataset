# hasnate/qwen3.5-4b-partcraft-cad

## Resumen

PartCraft v2 es un ajuste fino (LoRA fusionado) de Qwen/Qwen3.5-4B orientado a un nicho muy concreto: convertir peticiones en lenguaje natural de fabricación 3D en programas ejecutables de CadQuery. Lo desarrolla el usuario hasnate y se publica bajo licencia Apache-2.0. El modelo no está pensado para chat de un solo turno, sino para operar dentro de un bucle de agente con dos herramientas: `build(program)`, que ejecuta un programa completo y devuelve el veredicto del kernel CAD, y `edit(old, new)`, que sustituye un fragmento y recompila.

La relevancia práctica está en el método de evaluación: cada respuesta se juzga sin otro modelo de por medio, ejecutando el programa en un subproceso de CadQuery/OpenCascade, midiendo el sólido resultante (estanqueidad, caja envolvente, volumen) y decidiendo si es imprimible con un perfil fijado de PrusaSlicer. Sobre un banco congelado de 150 casos, el ajuste sube la tasa de ejecución del 2,7 % del modelo base al 53,3 %, y la tasa de piezas listas para imprimir al 48,3 %.

El checkpoint se distribuye en GGUF (Q8_0 y Q4_K_M) y como adaptador LoRA, con el repositorio completo ocupando 7,5 GB. Es un caso de estudio útil sobre ajuste fino de dominio con verificación determinista, más que un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto (familia Qwen3.5, clase causal-LM solo texto; sin torre de visión tras la fusión) |
| Parametros totales | 4B según el modelo base Qwen/Qwen3.5-4B (recuento no verificado en el repo) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 24.576 tokens durante el entrenamiento; el ejemplo de servicio usa `-c 49152` |
| Tipos de cuantizacion | GGUF Q8_0 (4,48 GB) y Q4_K_M (2,74 GB); adaptador LoRA en safetensors |
| Idiomas soportados | inglés (único idioma declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA), config/tokenizer JSON |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA de rango 32, alpha 64 y todas las capas lineales sobre un backbone cuantizado a 4 bits. El entrenamiento cubre 2 épocas con 24.576 tokens de contexto. El corpus son 2.578 transcripciones curadas de bucle de agente (6.641 objetivos de entrenamiento), en las que cada programa aceptado pasó por el mismo embudo de ejecutar, medir y filtrar por rebanada que se usa luego en la evaluación. Las filas que excedían el presupuesto de contexto se descartaron completas, no truncadas.

Detalles técnicos destacables: la pérdida usa una entropía cruzada troceada personalizada para evitar materializar el tensor completo de logits con un vocabulario de 248k; el adaptador se fusionó por la clase causal-LM solo texto (sin torre de visión), se exportó a GGUF con llama.cpp usando `--no-mtp` y se verificó a 32 bloques antes de cuantizar. El checkpoint publicado corresponde a la época 2. Existe también un modelo de etapa 2 entrenado con muestreo por rechazo on-policy (430 filas) que alcanzó 44,0 % de ejecución en el mismo banco, pero no forma parte de este repositorio y se sirvió en hardware alquilado con otra configuración, por lo que la diferencia no es atribuible solo al modelo.

## Capacidades

- Generación de código CadQuery a partir de peticiones de impresión 3D en inglés.
- Uso de herramientas en bucle de agente: `build(program)` y `edit(old, new)`; el modelo debe invocar `build` antes de responder.
- Razonamiento en modo thinking, con hasta 4 llamadas a herramienta por caso en la configuración de evaluación.
- Autocorrección iterativa: detecta errores de API y sólidos inválidos a partir del veredicto del kernel y reescribe fragmentos.
- Generación de texto conversacional en inglés.
- Capacidad de visión: el modelo base la tiene, pero este ajuste no (no contiene tensores `visual.*`).
- Multilingüismo: no disponible más allá del inglés declarado.

## Casos de uso

- Generación de piezas imprimibles bajo demanda: un usuario describe un objeto cotidiano (un colgador de pared, una caja de escritorio, un separador para tornillo M5) y el modelo produce un programa CadQuery que se ejecuta y se valida antes de devolverse.
- Integración en un pipeline de fabricación digital: el programa generado se pasa a PrusaSlicer con un perfil fijado y se comprueba estanqueidad y caja envolvente antes de enviarlo a impresión, lo que evita piezas no imprimibles.
- Automatización de catálogos paramétricos: el modelo puede editar fragmentos concretos de un programa existente mediante `edit`, útil para variar dimensiones de una familia de piezas sin reescribir todo el código.
- Asistente para usuarios no expertos en CAD: el bucle de herramientas devuelve veredictos del kernel, de modo que el usuario recibe un programa que ya se ejecutó correctamente en lugar de código sin verificar.
- Evaluación y benchmarking de agentes CAD: el banco congelado de 150 casos y el harness del repositorio sirven para comparar modelos en una tarea con verificación determinista, sin juez LLM.
- Prototipado de herramientas de diseño generativo: como base para experimentos de ajuste fino en dominios con verificador propio (geometría, simulación, compilación), replicando el embudo ejecutar-medir-filtrar.
- Servicio local en estación de trabajo: con Q4_K_M (2,74 GB) puede servirse con llama-server en una GPU de consumo para uso interactivo de un solo usuario.

## Benchmarks y rendimiento

Banco congelado de 150 casos (79 informales, 71 con dimensiones), disjunto de los prompts de entrenamiento. Q8_0, thinking activado, temperatura 0,6 / top_p 0,95 / top_k 20, máximo 4 llamadas a herramienta por caso, un intento.

| Brazo | Ejecuta | Listo para imprimir (e2e) | Geometría (e2e, solo casos puntuados) |
|---|---:|---:|---:|
| Qwen3.5-4B base | 2,7 % (4/150) | 2,7 % (4/150) | 0,0 % (0/146) |
| Este modelo | 53,3 % (80/150) | 48,3 % (72/149) | 10,1 % (9/89) |
| Profesor (DeepSeek V4.1 Flash) | 88,0 % (132/150) | 85,1 % (126/148) | 37,5 % (18/48) |

La mejora en ejecución es de 50,7 puntos sobre el base (79 victorias, 3 derrotas; McNemar exacto p = 3,8e-20; IC bootstrap pareado del 95 % [+42,0, +59,3] puntos). El perfil de fallos cambia: el base inventa llamadas a la API en 96 casos; el ajustado acierta la API y falla más tarde, normalmente por producir un sólido inválido (32 casos). La columna de geometría descansa en evidencia escasa: solo 19 de los 71 casos con dimensiones tienen comprobaciones dimensionales para este modelo, y ningún caso informal las tiene. La etapa 2 (no incluida en el repo) obtuvo 44,0 % de ejecución en el mismo banco.

## Requisitos de hardware

- VRAM estimada: alrededor de 5 GB para Q8_0 (4,48 GB de pesos más KV cache) y unos 3,5 GB para Q4_K_M (2,74 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM sirve para Q4_K_M; para Q8_0 con contexto largo (49.152 tokens) conviene 8-12 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 con margen amplio.
- Despliegue: llama-server (comando de ejemplo en la model card con `-ngl 99 -c 49152 --jinja --parallel 2`), llama.cpp para exportación y cuantización; el adaptador LoRA se carga con `PeftModel.from_pretrained` y se fusiona con la ruta `--merge-only` del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PartCraft v2 (este) | 4B (base Qwen3.5-4B) | 24.576 en entrenamiento; 49.152 en servicio | CadQuery en bucle de agente | Apache-2.0 | GGUF Q8_0/Q4_K_M y LoRA en HF |
| Qwen/Qwen3.5-4B base | 4B | no disponible | Texto general, visión | no disponible en la información | HF |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | Generación de código general | no disponible | no disponible |

El modelo base ejecuta solo el 2,7 % de los casos del banco, frente al 53,3 % del ajustado; el profesor alcanza el 88,0 %, pero es un modelo de otra escala y no se distribuye como alternativa directa. No hay en la información proporcionada otros modelos comparables ajustados específicamente a CadQuery.

## Limitaciones y advertencias

- El checkpoint espera un cliente que ejecute `build`/`edit` y devuelva los veredictos; el chat de un solo turno queda fuera de su formato de entrenamiento y puntúa mucho peor.
- Solo inglés declarado; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación de API reducido respecto al base, pero persiste el fallo por sólidos inválidos (32 de los casos fallidos).
- La métrica de geometría se apoya en una muestra pequeña (19 casos con comprobaciones dimensionales); no debe extrapolarse.
- Sin capacidad de visión pese a que el modelo base la tiene: el adaptador se fusionó por la clase solo texto.
- El modelo de etapa 2 (44,0 % de ejecución) no está en este repositorio y su comparación no es limpia por diferencias de hardware y servicio.
- Licencia Apache-2.0: uso comercial permitido, pero conviene revisar las obligaciones de atribución y el estado del modelo base.
- El tamaño del repo (7,5 GB) incluye adaptador, evaluación y procedencia; no debe inferirse VRAM del recuento de parámetros sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hasnate/qwen3.5-4b-partcraft-cad
- Repositorio GitHub de PartCraft: https://github.com/HasNate618/partcraft
- Dataset PartCraft v2: https://huggingface.co/datasets/hasnate/partcraft-cad
- Documentación de CadQuery: https://cadquery.readthedocs.io/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
