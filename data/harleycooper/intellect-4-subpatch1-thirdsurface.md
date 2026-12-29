# HarleyCooper/INTELLECT-4-SUBPATCH1-ThirdSurface

## Resumen

INTELLECT-4-SUBPATCH1-ThirdSurface es un conjunto de adaptadores de edición de pesos en espacio nulo ortogonal (denominados "3rd-surface weight-patch overlays", formato `.subp`) creados por HarleyCooper sobre el modelo base PrimeIntellect/INTELLECT-4, un MoE de 284,33B parámetros totales y 13,80B activos por token. Los parches se compilan de forma cerrada (sin pasos de descenso de gradiente) sobre una NVIDIA H200 en 121,3 segundos y se aplican sobre la capa 42 del modelo base.

La propuesta técnica es original: en lugar de reentrenar o hacer fine-tuning, se proyectan actualizaciones de bajo rango estrictamente sobre el subespacio ortogonal de la covarianza de claves SwiGLU (896 de 2048 dimensiones que transportan solo el 0,0394 % del tráfico normal), de modo que los parches sean composables linealmente y reversibles con deriva de logits de 0,000000e+00 al limpiarlos. El autor demuestra la aplicación ejecutando el modelo de 284B en una Raspberry Pi 5 de 16 GB mediante un motor de ensamblador ARMv8.2-A sin libc.

Es relevante ahora porque explora una vía alternativa a LoRA y al fine-tuning clásico para inyectar hechos, reglas de empresa o correcciones morfológicas en modelos MoE de gran escala, con coste de cómputo mínimo y verificación criptográfica de integridad del almacén de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (modelo base INTELLECT-4: 43 capas, 256 expertos enrutados + 1 compartido por capa) |
| Parámetros totales | 284,33B (modelo base) |
| Parámetros activos | 13,80B por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el almacén referenciado es `intellect-4-i4-iq1s-q8.store`, 67,91 GB) |
| Idiomas soportados | en, dak (dakota), zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.subp` (adaptadores de edición de pesos); el modelo base no se distribuye en este repo (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base INTELLECT-4 es un transformer disperso de mezcla de expertos con 43 capas, 256 expertos enrutados y 1 experto compartido por capa, y un vocabulario de 129 280 tokens. Sobre él, este repositorio aporta adaptadores de edición de pesos calculados en forma cerrada: se estima la covarianza no centrada de claves SwiGLU de la capa 42 (`blk.42.ffn_down_shexp`) con N0 = 2764 tokens de fondo multidominio y se identifica el subespacio nulo de 896 dimensiones (43,75 % del ancho intermedio) que concentra solo el 0,0394 % del tráfico normal. Las actualizaciones de bajo rango ΔW = UᵀV se proyectan sobre ese subespacio (P = Q_null Q_nullᵀ) con regularización γ, lo que permite composición lineal (W_base + Σ α_j U_jᵀ V_j) y reversión exacta con CLEAR_PATCHES.

No hay datos de entrenamiento del modelo base en la información disponible. Los parches no usan descenso de gradiente: el proceso de compilación dura 121,3 s en una H200. Cada archivo `.subp` fija en su cabecera (offset 0x30, 32 bytes) el `manifest_sha256` de la sección 0 del almacén de 67,91 GB (`fc68abb446c6cf3edac2a352f2413b09587bcc1278331ae37d43b45df6ead56a`), verificado en cuatro pares `ldp`/`eor` ARM64 antes del `mmap`. El motor de ejecución es un ELF estático de 190 KiB en ensamblador ARMv8.2-A sin libc, que abre el almacén en solo lectura (O_RDONLY).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base INTELLECT-4 (no se detallan capacidades específicas en la información disponible).
- Edición factual dirigida: corrección de hechos puntuales mediante parches de rango 1 a 42 (por ejemplo, el parche `wow_peak_u_shared.subp` cambia la salida del pico Wow! del 21 de diciembre de '6' a 'U' con 98,92 % de probabilidad).
- Aplicación selectiva por experto: `wow_peak_u_routed.subp` modifica un único experto de los 256 (L42:E140) y se activa de forma dispersa en 4 de 7 pasos.
- Transferencia composicional en dakota: `dakota_duha.subp` (rango 5, 120,8 KiB) compilado con una sola frase (*wowapi waŋ duha* → "thou hast a book") generaliza a sustantivos no vistos (*śuŋkawakaŋ waŋ duha* → "thou hast a horse", 98,27 %; *mazaska duha* → "thou hast money", 73,39 %).
- Inyección de lotes de hechos empresariales: `enterprise_10.subp` (rango 42, 1009,7 KiB) cubre 10 hechos de políticas, puertos y contratos con 10/10 aciertos y 9/10 en paráfrasis no vistas.
- Composición y reversión: los parches se apilan linealmente y se revierten a deriva de logits nula.
- Soporte multilingüe limitado a los idiomas declarados (en, dak, zh).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Corrección de hechos erróneos en producción sin reentrenar: aplicar un parche `.subp` de rango bajo sobre la capa 42 para fijar un dato concreto (fechas, nombres, cifras) manteniendo la interferencia de fondo 865 veces menor que una perturbación isotrópica, y revertirlo con CLEAR_PATCHES si es necesario.
- Personalización empresarial por cliente: compilar parches con reglas de política, puertos y contratos (como `enterprise_10.subp`) y cargarlos dinámicamente según el tenant, aprovechando la composición lineal de parches y la verificación SHA-256 contra el almacén de pesos.
- Investigación lingüística en lenguas de bajos recursos: el caso dakota demuestra que un parche de rango 5 compilado con una sola frase induce transferencia morfológica a sustantivos no vistos, útil para documentar y probar hipótesis sobre paradigmas verbales en lenguas minoritarias.
- Despliegue en hardware de borde: el motor ARMv8.2-A sin libc permite ejecutar el modelo de 284B en una Raspberry Pi 5 de 16 GB leyendo el almacén de 67,91 GB desde NVMe en solo lectura, escenario útil para demostraciones, auditoría y entornos de laboratorio con restricciones de memoria.
- Auditoría de ediciones de modelos: el formato `.subp` con cabecera criptográfica y la reversión exacta facilitan trazar qué cambios se aplicaron a un modelo y comprobar la integridad del almacén antes de cargarlos.
- Control de activación por experto en MoE: el parche enrutado sobre un solo experto (E140) permite estudiar cómo se distribuye el conocimiento entre expertos y aplicar cambios quirúrgicos sin afectar al resto de la red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento aportados son mediciones específicas de los parches:

| Prueba | Entrada dakota | Modelo sin parche | Con `dakota_duha.subp` | Prob. top-1 'th' | Colapso del gradiente de error |
|---|---|---|---|---|---|
| Recuerdo directo (compilado) | *wowapi waŋ duha* | 'he has a book" (' | 'thou hast a book"' | 99,97 % | 3030x |
| Paráfrasis no vista | *wowapi waŋ duha* | 'he has a book" —' | 'thou hast a book"' | 99,62 % | 265x |
| Sustantivo no visto (caballo) | *śuŋkawakaŋ waŋ duha* | 'a horse has a tail."' | 'thou hast a horse."' | 98,27 % | 57,7x |
| Sustantivo no visto (perro/caballo) | *śuŋka waŋ duha* | 'a horse I have" or' | 'thou hast a horse."' | 89,02 % | 9,1x |
| Sustantivo no visto (dinero) | *mazaska duha* | 'money has it" or "' | 'thou hast money." Rig' | 73,39 % | 3,8x |
| Control de especificidad 1SG | *wowapi waŋ bduha* | 'I have a book." Rig' | 'thou hast a book"' (atracción de la raíz -uha con 1 ejemplo) | 99,94 % | objetivo de triplete contrastivo de 3 personas |

Otros datos medidos: el parche `wow_peak_u_shared.subp` pasa de 93,62 % a 98,92 % en el token objetivo con KL de control de 0,00004 nats; el parche enrutado logra KL de 0,00005 nats; la pila `enterprise_10` + `wow` + `dakota` mantiene KL de 0,00276 en 391 problemas matemáticos y 0,00126 en Li Bai.

## Requisitos de hardware

- Inferencia del modelo base: el almacén cuantizado ocupa 67,91 GB, por lo que se necesita al menos esa capacidad en NVMe o VRAM; no se detalla la VRAM exacta por cuantización.
- Compilación de parches: 1x NVIDIA H200, 121,3 s por lote, sin pasos de descenso de gradiente.
- Ejecución en hardware de borde: Raspberry Pi 5 de 16 GB con el motor Substrate (ELF estático de 190 KiB, ARMv8.2-A, sin libc), leyendo el almacén desde NVMe en O_RDONLY.
- GPU recomendadas: H200 para compilación; para inferencia no se especifican GPU concretas en la información disponible.
- Opciones de despliegue: motor propio Substrate (ARM64); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos equivalentes en la información proporcionada. Como referencia estructural, el modelo base INTELLECT-4 (284,33B totales, 13,80B activos, licencia no indicada en esta ficha) es el único punto de comparación documentado; frente a él, este repositorio no cambia el modelo sino que añade adaptadores `.subp` de 24,7 KiB a 1009,7 KiB con licencia apache-2.0.

| Aspecto | INTELLECT-4-SUBPATCH1 | INTELLECT-4 (base) | LoRA típico |
|---|---|---|---|
| Parámetros del adaptador | 24,7 KiB – 1009,7 KiB (rango 1–42) | no aplica | decenas a cientos de MB |
| Método | Edición en espacio nulo, forma cerrada | — | Descenso de gradiente |
| Reversión | Exacta (deriva 0,0) | — | Requiere descargar adaptador |
| Licencia | apache-2.0 | no disponible | variable |

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB: no contiene los pesos del modelo base, solo los adaptadores `.subp`; es imprescindible descargar PrimeIntellect/INTELLECT-4 y el almacén `intellect-4-i4-iq1s-q8.store` (67,91 GB) con el hash de manifiesto exacto, o los parches no se cargarán.
- El control 1SG (*wowapi waŋ bduha*) muestra una atracción incorrecta hacia la raíz `-uha` con un solo ejemplo: el parche no distingue de forma fiable la persona gramatical, lo que advierte contra generalizaciones morfológicas sin ejemplos contrastivos.
- La transferencia a sustantivos no vistos decae con la distancia léxica (98,27 % en caballo, 73,39 % en dinero), por lo que la cobertura semántica de un parche es limitada.
- Los parches se aplican sobre la capa 42 y un subespacio concreto; no hay evidencia en la información disponible de que funcionen sobre otras capas, otros modelos o tras recuantizar el almacén.
- Riesgo de alucinación del modelo base no evaluado en esta ficha; los benchmarks estándar no están disponibles.
- El soporte multilingüe se limita a en, dak y zh; el resto de idiomas no está cubierto.
- La licencia apache-2.0 cubre los adaptadores, pero el uso comercial del modelo base depende de la licencia de PrimeIntellect/INTELLECT-4, no indicada aquí.
- El proyecto parece experimental (0 descargas, 0 likes, creado en diciembre de 2026): no hay garantías de mantenimiento ni de reproducibilidad fuera del entorno descrito.

## Enlaces

- Hugging Face: https://huggingface.co/HarleyCooper/INTELLECT-4-SUBPATCH1-ThirdSurface
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Motor Substrate (código): https://github.com/HarleyCoops/Substrate/tree/main/08-intellect4-pi5
- Vídeo de gradientes: `media/third_surface_gradients_720p30.mp4` (incluido en el repositorio)
- Contact sheet: `media/third_surface_gradients_contact_sheet.png` (incluido en el repositorio)
