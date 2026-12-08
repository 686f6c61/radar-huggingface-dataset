# HyperionGrayAI/cybermodels-fused

## Resumen

Cybermodels Fused v0.1 es un adaptador PEFT de rango 12 publicado por Hyperion Gray (HyperionGrayAI) que fusiona tres adaptadores especializados de salida de rango 4 en un único artefacto. Los tres adaptadores originales se entrenaron sobre el modelo base congelado Qwennifer Flash BF16 para cubrir tres dominios concretos: internals de Windows, mantenimiento de drivers de Linux y defensa web orientada a navegador. La fusión se realizó sumando las actualizaciones lineales de cada adaptador con peso 1, sin entrenamiento adicional, por lo que el resultado equivale a la suma de las tres actualizaciones salvo redondeo en coma flotante.

El modelo no es un modelo completo, sino un adaptador LoRA que debe cargarse sobre su base (HyperionGrayAI/qwennifer-flash-bf16). Su relevancia es doble: por un lado, demuestra una técnica de composición de adaptadores especializados sin reentrenamiento; por otro, está orientado a un nicho técnico muy concreto (seguridad de sistemas y web) con soporte de recuperación aumentada mediante índices de referencia. El repositorio tiene un tamaño de 0.0 GB, lo que es coherente con un adaptador de bajo rango.

La información pública disponible es limitada: no se especifican idiomas soportados, no hay datos de benchmarks en la model card y el número de descargas es bajo (41). La licencia del adaptador es Apache-2.0, aunque el software de recuperación incluido es GPLv3 y las notas de referencia tienen licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) de rango 12 sobre transformer Qwennifer Flash BF16 |
| Parametros totales | No disponible (adaptador de bajo rango; el base requiere 148.4 GiB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador y helper BF16); software de recuperación GPLv3; notas de referencia CC BY 4.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es una actualización LoRA de rango 12 que resulta de fusionar tres adaptadores LoRA de rango 4 entrenados previamente sobre el modelo base congelado Qwennifer Flash BF16. La fusión consiste en la suma de las tres actualizaciones lineales con peso 1, equivalente a la suma de las matrices de bajo rango, sin entrenamiento adicional durante el merge. La actualización de `lm_head` afecta a 553 filas del vocabulario, lo que indica que parte del ajuste se aplicó sobre la cabeza de salida.

Los tres adaptadores originales se entrenaron con la herramienta GPUless sobre el base congelado. Cada uno cubría un dominio: internals de Windows, mantenimiento de drivers de Linux y defensa web orientada a navegador. La model card indica que los tres índices de referencia proporcionan el material de soporte en inferencia, lo que sugiere un flujo de recuperación aumentada (RAG) acoplado al adaptador. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto especializada en tres dominios técnicos: internals de Windows, mantenimiento de drivers de Linux y defensa web en el navegador.
- Soporte de recuperación aumentada mediante índices de referencia incluidos, activables de forma independiente con la herramienta `team_brief.py`.
- Fusión de conocimiento de tres adaptadores en un único artefacto, lo que permite desplegar un solo adaptador en lugar de tres.
- Integración con el ecosistema PEFT: carga mediante `PeftModel.from_pretrained`.
- Capacidad de ejecución en CPU mediante el flag `--device cpu`, además de la residencia en GPU por defecto.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia en diagnóstico de internals de Windows: el adaptador puede responder consultas sobre comportamiento del sistema y caché del navegador (por ejemplo, si un navegador puede cachear una respuesta con `Cache-Control: no-cache`), apoyándose en los índices de referencia para citar el material fuente.
- Mantenimiento de drivers de Linux: útil para consultas sobre compatibilidad, depuración y actualización de drivers en entornos de producción, con recuperación de documentación técnica asociada.
- Defensa web orientada a navegador: análisis de cabeceras, políticas de caché y comportamiento del cliente para revisiones de seguridad en aplicaciones web.
- Revisión de configuraciones de seguridad: el modelo puede contrastar políticas y cabeceras HTTP contra material de referencia, aunque requiere verificación manual de la redacción exacta.
- Formación técnica interna: generación de explicaciones de conceptos de seguridad de sistemas y web para equipos de desarrollo, con material de soporte recuperable.
- Prototipado de asistentes de nicho: al ser un adaptador ligero sobre un base grande, permite experimentar con especialización por dominio sin reentrenar el modelo completo.
- Reproducción de experimentos de fusión de adaptadores: el repositorio incluye `fuse.py` y `fusion.json` para recrear el adaptador y verificar versiones y hashes SHA-256 de cada componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los informes de benchmark se publican por separado y enlaza a una comparación medida de modelo individual y consejo en `evaluation/fusion-v0.1/README.md`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- El adaptador en sí es de bajo rango y ocupa un espacio mínimo (el repositorio figura como 0.0 GB).
- El modelo base Qwennifer Flash BF16 requiere 148.4 GiB solo para los pesos, más memoria adicional para la generación, según la model card.
- Por el tamaño del base, la inferencia en GPU requiere hardware de clase A100/H100 con suficiente VRAM; no cabe en GPU de consumo convencionales.
- Es posible ejecutar en RAM de host con `--device cpu`, a costa de latencia mucho mayor.
- Opciones de despliegue: PyTorch con CUDA, Transformers, Accelerate y PEFT; carga del adaptador mediante `PeftModel.from_pretrained(base, "HyperionGrayAI/cybermodels-fused", revision="v0.1")`.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA especializados en seguridad de sistemas) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El sistema puede declarar incorrectamente hechos de las fuentes y presentar paráfrasis como citas textuales; la model card recomienda verificar la redacción exacta contra los documentos enlazados.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- No se documenta la longitud de contexto del base ni del adaptador.
- Riesgo de alucinación en dominios técnicos donde el material de referencia no cubra la consulta.
- La licencia del adaptador es Apache-2.0, pero el software de recuperación incluido es GPLv3, lo que puede afectar a la distribución combinada en productos comerciales; las notas de referencia son CC BY 4.0 y requieren atribución.
- El adaptador depende de un modelo base concreto (Qwennifer Flash BF16); no es utilizable de forma autónoma.
- El número de descargas (41) y la ausencia de likes sugieren poca validación comunitaria; conviene tratarlo como experimental (v0.1).
- No hay benchmarks publicados en la información disponible, lo que impide evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HyperionGrayAI/cybermodels-fused
- Modelo base: https://huggingface.co/HyperionGrayAI/qwennifer-flash-bf16/tree/v0.1
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team/tree/v0.1
- Comparación de evaluación (referenciada en la model card): evaluation/fusion-v0.1/README.md
