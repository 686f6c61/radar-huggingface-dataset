# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke

## Resumen

Este repositorio contiene un adaptador LoRA de prueba (smoke test) construido sobre el modelo base `openai/gpt-oss-20b`. Lo publica el usuario charlie-halo en el contexto de la competición White Circle Halo Competition, en la pista `ft-gpt-oss`, y forma parte de una serie de artefactos que documentan un pipeline de ajuste supervisado (SFT) orientado a auditar brechas de cumplimiento del Reglamento Europeo de IA (EU AI Act). El autor lo describe explícitamente como un modelo no usable: es una verificación de cinco pasos cuyo objetivo es demostrar que la carga de datos, la evaluación, el guardado de checkpoints, la recarga del mejor checkpoint y el push a Hugging Face funcionan correctamente.

El adaptador se entrenó con la herramienta Halo 1.3.0 sobre 2 GPU H200 mediante HF Jobs, y el propio autor advierte que está "apenas entrenado". No debe emplearse para inferencia real ni como referencia de calidad. Su interés es fundamentalmente documental: sirve como plantilla reproducible de un flujo de SFT con LoRA sobre `gpt-oss-20b` y como punto de partida para las versiones completas del proyecto (el run completo y el modelo presentado a la competición).

Al estar construido sobre `openai/gpt-oss-20b`, hereda la arquitectura y las capacidades del modelo base, pero el adaptador en sí no aporta ninguna mejora funcional verificable. Cualquier evaluación de rendimiento debe hacerse sobre el modelo base o sobre las versiones completas del proyecto, no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `openai/gpt-oss-20b` (arquitectura del base: no detallada en la informacion disponible) |
| Parametros totales | No disponible (adaptador LoRA; el base `gpt-oss-20b` tiene 20 000 millones según su denominación) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en formato nativo de `gpt-oss-20b` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería PEFT sobre `openai/gpt-oss-20b`. El entrenamiento se ejecutó con Halo 1.3.0 en 2 GPU H200 a través de HF Jobs, en un pipeline de cinco pasos: carga de datos, evaluación, guardado, recarga del mejor checkpoint y push al Hub. Se realizaron además dos ejecuciones de corrección de plantilla (identificadas como `6b132783` y `6b132c10`). No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica del repositorio no está en el modelo sino en el flujo: documenta un pipeline de SFT reproducible con LoRA sobre un modelo de 20 000 millones de parámetros en hardware de datacenter, con evaluación y versionado integrados. El adaptador resultante está "apenas entrenado" según el autor, por lo que no refleja ninguna capacidad aprendida de forma significativa.

## Capacidades

- No se puede atribuir ninguna capacidad específica al adaptador: el autor indica explícitamente que no es un modelo usable.
- Las capacidades potenciales serían las del modelo base `openai/gpt-oss-20b` (generación de texto, razonamiento, código), pero no están verificadas ni documentadas en este repositorio.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Plantilla de pipeline SFT: sirve como referencia reproducible para montar un flujo de ajuste con LoRA sobre `gpt-oss-20b` usando Halo y HF Jobs, incluyendo carga de datos, evaluación y push al Hub.
- Verificación de infraestructura: permite comprobar que un entorno con 2 GPU H200 y Halo 1.3.0 ejecuta correctamente un ciclo completo de entrenamiento y guardado antes de lanzar runs costosos.
- Prueba de integración continua de herramientas de ajuste: útil para validar cambios en la librería Halo o en los scripts de entrenamiento (como los smokes de corrección de plantilla) sin consumir presupuesto de un run completo.
- Documentación de competición: sirve como artefacto de trazabilidad en la White Circle Halo Competition, mostrando el proceso intermedio hacia el modelo presentado (v5 Charlie).
- Base para experimentos de bajo coste: al ser un adaptador pequeño, se puede inspeccionar su estructura para entender la configuración de LoRA aplicada al modelo base.
- Referencia para auditoría de cumplimiento del EU AI Act: el proyecto completo (Space del autor) usa este tipo de pipelines para generar informes de brechas regulatorias; este smoke test documenta la fase de validación técnica de ese flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el adaptador está apenas entrenado y no debe usarse, por lo que no tiene sentido medir su rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base `gpt-oss-20b` no se especifica en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU H200; para inferencia del base se desconoce la recomendación oficial.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: no disponible para este adaptador (PEFT); el base podría desplegarse con las herramientas habituales, pero no se documenta aquí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada adaptadores LoRA comparables de la misma competición ni modelos de referencia con los que contrastar parámetros, contexto, rendimiento o licencia. El propio autor remite a otras versiones del mismo proyecto (run completo y v5 Charlie), que podrían servir de comparación cualitativa, pero no se aportan datos de rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo usable ("Do not use it"): el adaptador está apenas entrenado y no produce resultados fiables.
- No hay información sobre sesgos, alucinación o comportamiento en producción porque no se ha evaluado.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un artefacto de prueba no se recomienda su despliegue.
- El rendimiento y las capacidades dependen del modelo base `openai/gpt-oss-20b`, cuyas limitaciones no se detallan en este repositorio.
- No se documentan idiomas soportados ni longitud de contexto efectiva.
- El repositorio es de diciembre de 2026 y tiene muy poca tracción (42 descargas, 0 likes); no hay garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-smoke
- Run completo: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Modelo presentado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
